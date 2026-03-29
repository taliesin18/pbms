from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from app.db.base import Base

class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)
    job_name = Column(String(150), nullable=False)
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=False)

    description = Column(Text, nullable=True)
    medium = Column(String(50), nullable=True)
    quantity = Column(Integer, nullable=False)

    due_date = Column(DateTime, nullable=True)
    status = Column(String(50), nullable=False, default="pending")

    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    files = relationship("JobFile", back_populates="job")
    status_history = relationship("JobStatusHistory", back_populates="job")


class JobFile(Base):
    __tablename__ = "job_files"

    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(Integer, ForeignKey("jobs.id"), nullable=False)

    file_path = Column(String(255), nullable=False)
    uploaded_at = Column(DateTime, default=datetime.now)

    job = relationship("Job", back_populates="files")


class JobStatusHistory(Base):
    __tablename__ = "job_status_history"

    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(Integer, ForeignKey("jobs.id"), nullable=False)

    status = Column(String(50), nullable=False)
    changed_at = Column(DateTime, default=datetime.now)

    job = relationship("Job", back_populates="status_history")