PRAGMA foreign_keys = ON;
CREATE TABLE talleres (
            id TEXT PRIMARY KEY NOT NULL,
            nombre TEXT NOT NULL
        );
CREATE TABLE tareas (
            id INTEGER PRIMARY KEY CHECK (id >= 0),
            title TEXT NOT NULL,
            priority TEXT NOT NULL CHECK (priority IN ('alta', 'media', 'baja')),
            completed INTEGER NOT NULL CHECK (completed IN (0, 1)),
            taller_id TEXT REFERENCES talleres(id)
        );
