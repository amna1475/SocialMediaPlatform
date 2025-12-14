-- -- Migration script to add is_admin column to users table
-- -- Run this script on your PostgreSQL database

-- ALTER TABLE users ADD COLUMN IF NOT EXISTS is_admin BOOLEAN DEFAULT FALSE NOT NULL;

-- -- Optionally, set a specific user as admin (replace user_id with actual ID)
-- -- UPDATE users SET is_admin = TRUE WHERE user_id = 1;

