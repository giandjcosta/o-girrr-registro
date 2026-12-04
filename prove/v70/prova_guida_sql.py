"""Claude, 3 dicembre 2026: prove di sql/guida-70.sql (guida della 7.0, stato per squadra).
Solo PostgreSQL locale, mai Supabase: database usa e getta con curva_chk finta come quella della Curva.
Uso: sudo -u postgres python3 prove/v70/prova_guida_sql.py   (oppure PGHOST=127.0.0.1 con un utente che può creare database)"""
import os, subprocess, time
from pathlib import Path
R = Path(__file__).resolve().parents[2]
if os.environ.get('PGHOST') not in (None, '', '127.0.0.1', 'localhost'): raise SystemExit('PGHOST deve essere locale')
DB = 'girrr70_guida_%d_%d' % (os.getpid(), int(time.time()))
SQL = (R / 'sql' / 'guida-70.sql').read_text()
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
S = "select array_to_string(public.guida_stato(%s),',')"
G = "select public.guida_segna(%s)"
subprocess.run(['psql', '-X', '-q', '-d', 'postgres', '-c', 'create database ' + DB], check=True)
try:
    psql(SETUP)
    psql("create table curva_lock_copia as select * from curva_lock")
    psql(SQL)
    check('Lo script si applica una seconda volta senza errori', psql(SQL, ok=False).returncode == 0)
    out, e = come('anon', S % "'Oranje VC','oo'")
    check('Squadra nuova: nessuna guida vista', out == '' and not e)
    out, e = come('anon', G % "'Oranje VC','oo',array['index','albo']")
    check('Segna Home e Albo', not e)
    out, e = come('authenticated', G % "'Oranje VC','oo',array['albo','entra']")
    check('Ripetere una pagina non dà errore', not e)
    out, e = come('anon', S % "'Oranje VC','oo'")
    check('Lo stato torna uguale da un altro dispositivo: albo,entra,index', out == 'albo,entra,index')
    check('Una pagina già vista si conta una volta sola', psql("select count(*) from guida_private.viste where pagina='albo'").stdout.strip() == '1')
    check('Codice sbagliato: stato rifiutato', 'Codice non valido' in come('anon', S % "'Oranje VC','xx'")[1])
    check('Codice sbagliato: niente scritto', 'Codice non valido' in come('anon', G % "'Oranje VC','xx',array['curva']")[1])
    check('Squadra inesistente: rifiutata', 'Codice non valido' in come('anon', G % "'Nessuno','oo',array['curva']")[1])
    come('anon', G % "'Oranje VC','oo',array['Bad name','../x','ok-1']")
    check('Nomi di pagina non validi ignorati', psql("select string_agg(pagina,',' order by pagina) from guida_private.viste").stdout.strip() == 'albo,entra,index,ok-1')
    check('Oltre 40 pagine: rifiutato', 'Troppe pagine' in come('anon', G % "'Oranje VC','oo',array(select 'p'||g from generate_series(1,41) g)")[1])
    for r in ('anon', 'authenticated'):
        check(r.capitalize() + ': non legge la tabella', 'permission denied' in come(r, 'select count(*) from guida_private.viste')[1])
        check(r.capitalize() + ': non scrive direttamente', 'permission denied' in come(r, "insert into guida_private.viste(team,pagina) values ('X','a')")[1])
    check('Un altro ruolo senza grant non può chiamare le funzioni', 'permission denied' in come('girrr_altro', S % "'Oranje VC','oo'")[1])
    check('Funzioni SECURITY DEFINER con search_path fisso',
          psql("select string_agg(prosecdef::text||'|'||array_to_string(proconfig,','),';') from pg_proc where proname in ('guida_stato','guida_segna')").stdout.strip() == 'true|search_path=public, pg_temp;true|search_path=public, pg_temp')
    check('RLS attiva sulla tabella', psql("select relrowsecurity from pg_class where oid='guida_private.viste'::regclass").stdout.strip() == 't')
    check('I codici delle squadre non cambiano', psql("select count(*) from (select * from curva_lock except select * from curva_lock_copia) x").stdout.strip() == '0')
    check('Il codice non viene salvato nella tabella', psql("select count(*) from information_schema.columns where table_schema='guida_private' and column_name ilike '%code%'").stdout.strip() == '0')
    print('Prove: %d · Tutte superate' % len(ok))
finally:
    subprocess.run(['psql', '-X', '-q', '-d', 'postgres', '-c', 'drop database if exists ' + DB])
