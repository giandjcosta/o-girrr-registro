"""Claude, 3 dicembre 2026 (al posto di VSCode): prove di sql/consigli-70.sql (Consigli e idee, 7.0).
Solo PostgreSQL locale, mai Supabase: database usa e getta con curva_chk finta come quella della Curva.
Uso: sudo -u postgres python3 prove/v70/prova_consigli_sql.py   (oppure PGHOST=127.0.0.1 con un utente che può creare database)"""
import os, subprocess, time
from pathlib import Path
R = Path(__file__).resolve().parents[2]
if os.environ.get('PGHOST') not in (None, '', '127.0.0.1', 'localhost'): raise SystemExit('PGHOST deve essere locale')
DB = 'girrr70_consigli_%d_%d' % (os.getpid(), int(time.time()))
SQL = (R / 'sql' / 'consigli-70.sql').read_text()
def psql(sql, ok=True):
    p = subprocess.run(['psql', '-X', '-q', '-t', '-A', '-v', 'ON_ERROR_STOP=1', '-d', DB, '-c', sql], capture_output=True, text=True)
    if ok and p.returncode: raise SystemExit('ERRORE SQL: ' + p.stderr)
    return p
SETUP = r"""
do $$ begin if not exists (select 1 from pg_roles where rolname='anon') then create role anon; end if;
 if not exists (select 1 from pg_roles where rolname='authenticated') then create role authenticated; end if;
 if not exists (select 1 from pg_roles where rolname='girrr_altro') then create role girrr_altro; end if; end $$;
grant usage on schema public to anon, authenticated, girrr_altro;
create table curva_lock(team text primary key, h text);
create function curva_ok(p_team text, p_code text) returns boolean language sql stable security definer set search_path to 'public' as $$
 select exists(select 1 from curva_lock where team=p_team and h=md5(p_team||'|'||upper(coalesce(p_code,'')))) $$;
create function curva_chk(p_team text, p_code text) returns void language plpgsql security definer set search_path to 'public' as $$
 begin if not curva_ok(p_team,p_code) then raise exception 'Codice non valido'; end if; end $$;
insert into curva_lock values ('Oranje VC', md5('Oranje VC|OO'));
"""
ok = []
def check(l, x):
    if not x: raise SystemExit('FALLITA: ' + l)
    ok.append(l); print('ok ·', l)
def come(ruolo, sql):  # esegue come anon/authenticated/altro; restituisce (uscita, errore)
    p = psql('set role %s; %s' % (ruolo, sql), ok=False)
    return p.stdout.strip(), p.stderr
C = "select public.consiglio_crea(%s)"
subprocess.run(['psql', '-X', '-q', '-d', 'postgres', '-c', 'create database ' + DB], check=True)
try:
    psql(SETUP)
    psql(SQL)
    check('Lo script si applica una seconda volta senza errori', psql(SQL, ok=False).returncode == 0)
    out, e = come('anon', C % "'Oranje VC','oo','idea','  Una bella idea  ','  '")
    check('Anon con codice giusto: messaggio salvato (id uuid)', len(out) == 36 and not e)
    out, e = come('authenticated', C % "'Oranje VC','oo','reclamo','Altro','mail@esempio.it'")
    check('Authenticated con codice giusto: salvato', len(out) == 36 and not e)
    riga = psql("select team||'|'||tipo||'|'||testo||'|'||coalesce(contatto,'NULL')||'|'||stato from consigli_private.messaggi where tipo='idea'").stdout.strip()
    check('Testo ripulito, contatto vuoto = NULL, stato «in attesa»', riga == 'Oranje VC|idea|Una bella idea|NULL|in attesa')
    check('Codice sbagliato: rifiutato', 'Codice non valido' in come('anon', C % "'Oranje VC','xx','idea','Testo'")[1])
    check('Squadra inesistente: rifiutata', 'Codice non valido' in come('anon', C % "'Nessuno','oo','idea','Testo'")[1])
    check('Codice nullo: rifiutato', 'Codice non valido' in come('anon', C % "'Oranje VC',null,'idea','Testo'")[1])
    check('Tipo sconosciuto: rifiutato', 'Tipo non valido' in come('anon', C % "'Oranje VC','oo','spam','Testo'")[1])
    check('Messaggio vuoto: rifiutato', 'Messaggio non valido' in come('anon', C % "'Oranje VC','oo','idea','   '")[1])
    check('Messaggio oltre 1000 caratteri: rifiutato', 'Messaggio non valido' in come('anon', C % ("'Oranje VC','oo','idea',repeat('x',1001)"))[1])
    check('Contatto oltre 160 caratteri: rifiutato', 'Contatto non valido' in come('anon', C % ("'Oranje VC','oo','idea','Testo',repeat('x',161)"))[1])
    for r in ('anon', 'authenticated'):
        check(r.capitalize() + ': non legge la tabella', 'permission denied' in come(r, 'select count(*) from consigli_private.messaggi')[1])
        check(r.capitalize() + ': non scrive direttamente nella tabella', 'permission denied' in come(r, "insert into consigli_private.messaggi(team,tipo,testo) values ('X','idea','t')")[1])
    check('Un altro ruolo senza grant non può chiamare la funzione', 'permission denied' in come('girrr_altro', C % "'Oranje VC','oo','idea','Testo'")[1])
    check('La funzione è SECURITY DEFINER con search_path fisso',
          psql("select prosecdef::text||'|'||array_to_string(proconfig,',') from pg_proc where proname='consiglio_crea'").stdout.strip() == 'true|search_path=public, pg_temp')
    check('RLS attiva sulla tabella', psql("select relrowsecurity from pg_class where oid='consigli_private.messaggi'::regclass").stdout.strip() == 't')
    check('Solo i due messaggi validi sono stati salvati', psql('select count(*) from consigli_private.messaggi').stdout.strip() == '2')
    print('Prove: %d · Tutte superate' % len(ok))
finally:
    subprocess.run(['psql', '-X', '-q', '-d', 'postgres', '-c', 'drop database if exists ' + DB])
