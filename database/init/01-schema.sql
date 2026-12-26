CREATE TABLE IF NOT EXISTS infrastructure_logs (
    id SERIAL PRIMARY KEY,
    service_name VARCHAR(100) NOT NULL,
    status VARCHAR(50) NOT NULL,
    message TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO infrastructure_logs (service_name, status, message)
VALUES
    ('backend', 'operational', 'FastAPI service initialized'),
    ('database', 'operational', 'PostgreSQL database initialized');
