from mysql.connector import connect
from fastapi import FastAPI, Request

app = FastAPI()


_connection = connect(
    user= 'Rakesh',
    password='rakesh',
    host='localhost',
    database='EmployeesStorage'
)

@app.post('/insert-data')
async def insert_data(request: Request):
    _cursor = _connection.cursor()
    _data = await request.json() 


    query_one = """
    CREATE TABLE IF NOT EXISTS employees_new (
        _id INT PRIMARY KEY,
        name VARCHAR(100),
        age INT,
        department VARCHAR(255)
    );
    """
    _cursor.execute(query_one)

    insert_query = """
    INSERT INTO employees_new (_id, name, age, department)
    VALUES (%s, %s, %s, %s)
    """

    employees = [(d["_id"], d["name"], d["age"], d["department"]) for d in _data]

  
    _cursor.executemany(insert_query, employees)
    _cursor.close()
    _connection.commit()

    return "employees successfully"

if __name__ == "__main__":
    app.run(host = 'localhost',
            port = 8000,
            debug = True
        )