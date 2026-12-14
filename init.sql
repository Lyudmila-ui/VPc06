BEGIN;

CREATE TABLE IF NOT EXISTS public.users (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL,
    age INT CHECK (age >= 0)
);

INSERT INTO public.users (name, age)
SELECT sample.name, sample.age
FROM (VALUES ('Анна', 24), ('Борис', 31), ('Вера', 28)) AS sample(name, age)
WHERE NOT EXISTS (
    SELECT 1
    FROM public.users AS existing
    WHERE existing.name = sample.name AND existing.age = sample.age
);

COMMIT;
