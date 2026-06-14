import asyncio
import asyncpg

async def create_db():
    # Connect to the default 'postgres' database to create a new one
    conn = await asyncpg.connect('postgresql://postgres:Admin12@localhost:5432/postgres')
    try:
        # We cannot use transactions for CREATE DATABASE
        await conn.execute('CREATE DATABASE clinic_db')
        print("Database 'clinic_db' created successfully.")
    except asyncpg.exceptions.DuplicateDatabaseError:
        print("Database 'clinic_db' already exists.")
    except Exception as e:
        print(f"Error creating database: {e}")
    finally:
        await conn.close()

asyncio.run(create_db())
