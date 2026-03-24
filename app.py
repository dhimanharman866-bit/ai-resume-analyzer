from parser import parse_resume
from ml_model import predict
from scoring import score_resume
from utils import skill_gap
from pdf_utils import extract_from_pdf

file_path ="resumeaimlpdf.pdf"
text=extract_from_pdf(file_path)

data=parse_resume(text)
print("parsed resume")
print(data)

# converting data into string of skills that go to ml model
skill_text=" ".join(data.skills)

print("Extracted skills")
print(skill_text)

# preicting role
role=predict(skill_text)
print(role)

# scoring
score=score_resume(text)
print(score)
# skill gap
missing=skill_gap(role,data.skills)
print("missing skills:")
print(missing)
