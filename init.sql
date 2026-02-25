CREATE TABLE encrypted_logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    drone_id VARCHAR(50),
    encrypted_payload LONGTEXT,
    status_flag VARCHAR(20) DEFAULT 'ENCRYPTED',
    received_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);