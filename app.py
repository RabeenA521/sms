"""Student Management System - a small Flask CRUD application."""
import os

from flask import Flask, jsonify, render_template, request
from flask_sqlalchemy import SQLAlchemy

APP_VERSION = "1.0"

db = SQLAlchemy()


class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    program = db.Column(db.String(100), nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "program": self.program,
        }


def create_app(database_url=None):
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = database_url or os.environ.get(
        "DATABASE_URL", "sqlite:///students.db"
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    db.init_app(app)

    with app.app_context():
        db.create_all()

    @app.get("/")
    def index():
        return render_template("index.html", version=APP_VERSION)

    @app.get("/health")
    def health():
        return jsonify(status="ok", version=APP_VERSION)

    # 1. Add a student
    @app.post("/api/students")
    def add_student():
        data = request.get_json(silent=True) or {}
        missing = [f for f in ("name", "email", "program") if not data.get(f)]
        if missing:
            return jsonify(error="Missing fields: " + ", ".join(missing)), 400
        student = Student(
            name=data["name"], email=data["email"], program=data["program"]
        )
        db.session.add(student)
        db.session.commit()
        return jsonify(student.to_dict()), 201

    # 2. View all students
    @app.get("/api/students")
    def list_students():
        students = Student.query.order_by(Student.id).all()
        return jsonify([s.to_dict() for s in students])

    # 3. Update student information
    @app.put("/api/students/<int:student_id>")
    def update_student(student_id):
        student = db.session.get(Student, student_id)
        if student is None:
            return jsonify(error="Student not found"), 404
        data = request.get_json(silent=True) or {}
        for field in ("name", "email", "program"):
            if data.get(field):
                setattr(student, field, data[field])
        db.session.commit()
        return jsonify(student.to_dict())

    # 4. Delete a student
    @app.delete("/api/students/<int:student_id>")
    def delete_student(student_id):
        student = db.session.get(Student, student_id)
        if student is None:
            return jsonify(error="Student not found"), 404
        db.session.delete(student)
        db.session.commit()
        return jsonify(message="Student deleted")

    return app
