-- Guida della 7.0 (Claude, 3 dicembre 2026): quali guide ha già visto ogni squadra, uguale su telefono e PC.
-- Permesso di Gianluca (3 dicembre 2026): tabella nuova, dati usati solo per non mostrare la guida due volte;
-- non modifica dati passati, non tocca i codici delle squadre e non chiede di reinserirli.
-- Il codice si controlla con la funzione già esistente curva_chk (sola lettura). Il codice non viene salvato qui.
-- Ritorno indietro:
-- drop function if exists public.guida_segna(text,text,text[]);
-- drop function if exists public.guida_stato(text,text);
-- drop schema if exists guida_private cascade;
-- Prova: prove/v70/prova_guida_sql.py (PostgreSQL locale).

create schema if not exists guida_private;
revoke all on schema guida_private from public, anon, authenticated;

create table if not exists guida_private.viste(
  team text not null check (char_length(team) between 1 and 60),
  edizione text not null default '70' check (edizione ~ '^[0-9]{2,3}$'),
  pagina text not null check (pagina ~ '^[a-z][a-z0-9-]{0,31}$'),
  vista timestamptz not null default now(),
  primary key (team, edizione, pagina)
);
alter table guida_private.viste enable row level security;
revoke all on guida_private.viste from public, anon, authenticated;

-- Pagine già viste dalla squadra (edizione 7.0).
create or replace function public.guida_stato(p_team text, p_code text)
returns text[]
language plpgsql
security definer
set search_path = public, pg_temp
as $f$
begin
  perform curva_chk(p_team, p_code);
  return coalesce((select array_agg(pagina order by pagina) from guida_private.viste
                   where team = p_team and edizione = '70'), '{}');
end
$f$;

-- Segna come viste fino a 40 pagine; una pagina già segnata resta com'era (si conta una volta sola).
create or replace function public.guida_segna(p_team text, p_code text, p_pagine text[])
returns void
language plpgsql
security definer
set search_path = public, pg_temp
as $f$
begin
  perform curva_chk(p_team, p_code);
  if p_pagine is null or cardinality(p_pagine) = 0 then return; end if;
  if cardinality(p_pagine) > 40 then raise exception 'Troppe pagine'; end if;
  insert into guida_private.viste(team, edizione, pagina)
  select p_team, '70', x from unnest(p_pagine) as x
  where x ~ '^[a-z][a-z0-9-]{0,31}$'
  on conflict do nothing;
end
$f$;

revoke all on function public.guida_stato(text,text) from public;
revoke all on function public.guida_segna(text,text,text[]) from public;
grant execute on function public.guida_stato(text,text) to anon, authenticated;
grant execute on function public.guida_segna(text,text,text[]) to anon, authenticated;
