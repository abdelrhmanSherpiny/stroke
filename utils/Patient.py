from pydantic import BaseModel, Field
from typing import Literal


class Patient(BaseModel):
    gender: Literal["Male", "Female"] = Field(description="Patient gender")
    age: float = Field(description="Age in years", ge=0, le=120)
    hypertension: Literal[0, 1] = Field(description="Hypertension status: 0=No, 1=Yes")
    heart_disease: Literal[0, 1] = Field(description="Heart disease status: 0=No, 1=Yes")
    ever_married: Literal["Yes", "No"] = Field(description="Marital status")
    work_type: Literal["Private", "Self-employed", "Govt_job", "children", "Never_worked"] = Field(description="Type of work")
    residence_type: Literal["Urban", "Rural"] = Field(description="Type of residence")
    avg_glucose_level: float = Field(description="Average glucose level", ge=0, le=500)
    bmi: float = Field(description="Body Mass Index (can be null)", ge=10, le=100)
    smoking_status: Literal["formerly smoked", "never smoked", "smokes", "Unknown"] = Field(description="Smoking status")