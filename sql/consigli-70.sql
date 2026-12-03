-- Consigli e idee 7.0 (2 dicembre 2026, proposta di VSCode).
-- Solo proposta: non applicare senza il «Vai» esplicito di Gianluca.
-- Ritorno indietro:
-- drop function if exists public.consiglio_crea(text,text,text,text,text);
-- drop table if exists consigli_private.messaggi;
-- drop schema if exists consigli_private cascade;
-- Non applicato a Supabase. Provato solo su PostgreSQL 16 locale: prove/v70/prova_consigli_sql.py (3 dicembre 2026).

create schema if not exists consigli_private;
revoke all on schema consigli_private from public, anon, authenticated;

create table if not exists consigli_private.messaggi(
  id uuid primary key default gen_random_uuid(),
  team text not null,
  tipo text not null check (tipo in ('consiglio','reclamo','parere','idea')),
  testo text not null check (char_length(testo) between 1 and 1000),
  contatto text check (contatto is null or char_length(contatto) <= 160),
  stato text not null default 'in attesa' check (stato in ('in attesa','preso in considerazione','chiuso')),
  creato timestamptz not null default now()
);
create index if not exists consigli_messaggi_stato on consigli_private.messaggi(stato, creato desc);
alter table consigli_private.messaggi enable row level security;
revoke all on consigli_private.messaggi from public, anon, authenticated;

create or replace function public.consiglio_crea(
  p_team text,
  p_code text,
  p_tipo text,
  p_testo text,
  p_contatto text default null
)
returns uuid
language plpgsql
security definer
set search_path = public, pg_temp
as $f$
declare
  r uuid;
begin
  perform curva_chk(p_team, p_code);
  if p_tipo not in ('consiglio','reclamo','parere','idea') then
    raise exception 'Tipo non valido';
  end if;
  if p_testo is null or char_length(trim(p_testo)) = 0 or char_length(p_testo) > 1000 then
    raise exception 'Messaggio non valido';
  end if;
  if p_contatto is not null and char_length(p_contatto) > 160 then
    raise exception 'Contatto non valido';
  end if;
  insert into consigli_private.messaggi(team,tipo,testo,contatto)
  values (p_team,p_tipo,trim(p_testo),nullif(trim(coalesce(p_contatto,'')),''))
  returning id into r;
  return r;
end
$f$;

revoke all on function public.consiglio_crea(text,text,text,text,text) from public;
grant execute on function public.consiglio_crea(text,text,text,text,text) to anon, authenticated;
