-- «Старт у залі» v51 — сховище для прикладів виконання вправ (відеокліпів).
-- Скопіюй усе це у Supabase -> SQL Editor -> New query -> Run  (потрібно один раз).
--
-- Бакет ПРИВАТНИЙ: кліпи — уривки чужих відео, тож публічних посилань немає.
-- Додаток відтворює кліп через підписане посилання на 1 годину (createSignedUrl),
-- а читати, писати й видаляти може лише власник (перший сегмент шляху = user_id).
-- Ліміт файлу — 10 МБ (30-секундний кліп ~480p важить ~1–3 МБ), лише відео.

-- 1) Бакет
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('exclips', 'exclips', false, 10485760, array['video/webm','video/mp4'])
on conflict (id) do update
  set public = false,
      file_size_limit = 10485760,
      allowed_mime_types = array['video/webm','video/mp4'];

-- 2) Політики доступу (лише своя тека <user_id>/...)
drop policy if exists "exclips_select_own" on storage.objects;
drop policy if exists "exclips_insert_own" on storage.objects;
drop policy if exists "exclips_update_own" on storage.objects;
drop policy if exists "exclips_delete_own" on storage.objects;

create policy "exclips_select_own" on storage.objects
  for select to authenticated
  using ( bucket_id = 'exclips'
          and (storage.foldername(name))[1] = auth.uid()::text );

create policy "exclips_insert_own" on storage.objects
  for insert to authenticated
  with check ( bucket_id = 'exclips'
               and (storage.foldername(name))[1] = auth.uid()::text );

create policy "exclips_update_own" on storage.objects
  for update to authenticated
  using      ( bucket_id = 'exclips'
               and (storage.foldername(name))[1] = auth.uid()::text )
  with check ( bucket_id = 'exclips'
               and (storage.foldername(name))[1] = auth.uid()::text );

create policy "exclips_delete_own" on storage.objects
  for delete to authenticated
  using      ( bucket_id = 'exclips'
               and (storage.foldername(name))[1] = auth.uid()::text );

-- Перевірка: має повернути один рядок з public = false
select id, public, file_size_limit, allowed_mime_types from storage.buckets where id = 'exclips';
