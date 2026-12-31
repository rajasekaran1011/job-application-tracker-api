from fastapi import Query
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from database import get_connection

app = FastAPI(title="Job Application Tracker API")


class Application(BaseModel):
    company: str
    role: str
    status: str = "Applied"


class StatusUpdate(BaseModel):
    status: str


@app.get("/")
def home():
    return {"message": "Job Tracker API is running"}


@app.post("/applications", status_code=201)
def add_application(application: Application):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        sql = "INSERT INTO applications (company, `role`, `status`) VALUES (%s, %s, %s)"
        values = (application.company, application.role, application.status)
        cursor.execute(sql, values)
        conn.commit()
        return {"id": cursor.lastrowid, **application.model_dump()}
    finally:
        cursor.close()
        conn.close()


@app.patch("/applications/{application_id}")
def update_status(application_id: int, update: StatusUpdate):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True, buffered=True)
    try:
        cursor.execute(
            "UPDATE applications SET `status` = %s WHERE id = %s",
            (update.status, application_id)
        )
        cursor.execute(
            "SELECT * FROM applications WHERE id = %s",
            (application_id,)
        )
        application = cursor.fetchone()
        if application is None:
            raise HTTPException(status_code=404, detail="Application not found")
        conn.commit()
        return application
    finally:
        cursor.close()
        conn.close()


@app.delete("/applications/{application_id}")
def delete_application(application_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "DELETE FROM applications WHERE id = %s",
            (application_id,)
        )
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Application not found")
        conn.commit()
        return {"message": "Application deleted"}
    finally:
        cursor.close()
        conn.close()

@app.get("/applications")
def get_applications(
    status: str | None = None,
    company: str | None = None,
    limit: int = Query(10, ge=1, le=100),
    offset: int = Query(0, ge=0)
):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        query = "SELECT * FROM applications WHERE 1=1"
        params = []

        if status:
            query += " AND `status` = %s"
            params.append(status)

        if company:
            query += " AND company LIKE %s"
            params.append(f"%{company}%")

        query += " ORDER BY id LIMIT %s OFFSET %s"
        params.extend([limit, offset])
        cursor.execute(query, tuple(params))
        return cursor.fetchall()
    finally:
        cursor.close()
        conn.close()