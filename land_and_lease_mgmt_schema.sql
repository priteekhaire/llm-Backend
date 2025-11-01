-- Create countries table
CREATE TABLE countries (
    id SERIAL PRIMARY KEY,
    uuid UUID DEFAULT gen_random_uuid(),
    name VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP
);

-- Create states table
CREATE TABLE states (
    id SERIAL PRIMARY KEY,
    country_id INTEGER NOT NULL,
    uuid UUID DEFAULT gen_random_uuid(),
    name VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP
    FOREIGN KEY (country_id) REFERENCES countries(id)
);

-- Create roles table
CREATE TABLE roles (
    id SERIAL PRIMARY KEY,
    uuid UUID DEFAULT gen_random_uuid(),
    name VARCHAR(255) NOT NULL,
    identifier VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP
);

-- Create users table
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    role_id INTEGER NOT NULL,
    uuid UUID DEFAULT gen_random_uuid(),
    first_name VARCHAR(255) NOT NULL,
    last_name VARCHAR(255),
    email VARCHAR(255) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP,
    FOREIGN KEY (role_id) REFERENCES roles(id)
);

-- Create groups table
CREATE TABLE groups (
    id SERIAL PRIMARY KEY,
    group_name VARCHAR(255) NOT NULL,
    is_active BOOLEAN DEFAULT TRUE,
    user_id INTEGER NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

-- Create companies table
CREATE TABLE companies (
    id SERIAL PRIMARY KEY,
    uuid UUID DEFAULT gen_random_uuid(),
    group_id INTEGER NOT NULL,
    company_name VARCHAR(255) NOT NULL,
    address_line_1 VARCHAR(255),
    address_line_2 VARCHAR(255),
    user_id INTEGER,
    country_id INTEGER,
    state_id INTEGER,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP,
    FOREIGN KEY (group_id) REFERENCES groups(id),
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (country_id) REFERENCES countries(id),
    FOREIGN KEY (state_id) REFERENCES states(id)
);

-- Create addresses table
CREATE TABLE addresses (
    id SERIAL PRIMARY KEY,
    uuid UUID DEFAULT gen_random_uuid(),
    address_type VARCHAR(20) CHECK (address_type IN ('person', 'client')),
    address_title VARCHAR(255),
    name VARCHAR(255),
    forename VARCHAR(255),
    street_or_number VARCHAR(255),
    district VARCHAR(255),
    state_id INTEGER,
    country_id INTEGER,
    status VARCHAR(50) CHECK (status IN ('contracting_part', 'owner', 'client_member', 'customer_or_supplier')),
    processing_indicator_1 VARCHAR(255),
    processing_indicator_2 VARCHAR(255),
    processing_indicator_3 VARCHAR(255),
    processing_indicator_4 VARCHAR(255),
    telephone_prefix VARCHAR(10),
    telephone_number VARCHAR(20),
    fax_prefix VARCHAR(10),
    fax_number VARCHAR(20),
    mobile_prefix VARCHAR(10),
    mobile_number VARCHAR(20),
    is_active BOOLEAN DEFAULT TRUE,
    company_id INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP,
    created_by INTEGER,
    updated_by INTEGER,
    FOREIGN KEY (state_id) REFERENCES states(id),
    FOREIGN KEY (country_id) REFERENCES countries(id),
    FOREIGN KEY (company_id) REFERENCES companies(id),
    FOREIGN KEY (created_by) REFERENCES users(id),
    FOREIGN KEY (updated_by) REFERENCES users(id)
);

-- Create addresses_banks table
CREATE TABLE addresses_banks (
    id SERIAL PRIMARY KEY,
    address_id INTEGER NOT NULL,
    uuid UUID DEFAULT gen_random_uuid(),
    bank_name VARCHAR(255) NOT NULL,
    bin VARCHAR(255),
    bic VARCHAR(255),
    country_id INTEGER,
    company_id INTEGER,
    is_active BOOLEAN DEFAULT TRUE,
    created_by INTEGER,
    updated_by INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP,
    FOREIGN KEY (address_id) REFERENCES addresses(id),
    FOREIGN KEY (country_id) REFERENCES countries(id),
    FOREIGN KEY (company_id) REFERENCES companies(id),
    FOREIGN KEY (created_by) REFERENCES users(id),
    FOREIGN KEY (updated_by) REFERENCES users(id)
);

