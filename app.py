import config
from pdfreader import SimplePDFViewer
from google import genai
import json
def extract_pdf_text(pdf):
  viewer = SimplePDFViewer(pdf)
  viewer.navigate(1)
  viewer.render()
  text = "".join(viewer.canvas.strings)
  return text.strip()

def analyze_resume(job_descrition,resume_text):
  structure = json.dumps({
    "candidate_qualification": [],
    "candidate_skills": [],
    "candidate_experience": [],
    "gaps": [],
    "missing_skills": [],
    "mistakes": [],
    "improvements": [],
  }, indent=2)
  instruction = f"""
    Analyze the given resume and return the structured output matching this JSON example:
    {structure}
    
    rules:
    1. Use only skills stated in the resume; do not assume any others.
    2. Compare the resume with the provided job description.
    3. Return only one valid JSON object, without Markdown fences or surrounding prose.
  """
  message = f"""compare this with the against the job description and give me the structured output in json formate 
  resume_text:
  {resume_text}
  
  instruction:
  {instruction}
  
  structure:
  {structure}
  
  job_description:
  {job_descrition}
  """
  client = genai.Client()
  interaction = client.interactions.create(
    model=config.GEMINI_MODEL,
    system_instruction=config.SYSTEM_PROMPT,
    input=message,
    generation_config={
      'temperature': 0.7,
      'max_output_tokens': 1024,
      'thinking_level': 'low',
    },
  )
  response_text = interaction.output_text
  if not response_text:
    raise ValueError("Gemini returned an empty response.")
  try:
    return json.loads(response_text)
  except json.JSONDecodeError as error:
    raise ValueError(
      f"Gemini returned invalid JSON (line {error.lineno}, column {error.colno})."
    ) from error

def generate_structure_output(structured_analysis):
  output_schema = json.dumps({
    "strengths": "",
    "gaps": "",
    "missing_or_weak_skills": "",
    "improvement_suggestions": "",
    "overall_summary": "",
  }, indent=2)
  instructions = f"""You write short, honest resume feedback for a candidate.
  {json.dumps(structured_analysis, indent=2)}
  
  You receive JSON that was built from a resume and a job description.
  Reply with JSON only, using exactly these keys. Every value is a string.
  Use this JSON shape:
  {output_schema}
  
  Rules:
  - Write the first four values as Markdown bullet lists, one point per line ("- point").
  - Write "overall_summary" as one short paragraph.
  - Never leave a value empty. If a section has nothing to report, say so in one bullet,
    such as "- Nothing further was identified from the provided resume."
  - Put specific tools and technologies in "missing_or_weak_skills", and put experience,
    qualifications and responsibilities in "gaps", so the two do not repeat each other.
  - Base everything on the JSON you are given, and do not invent anything new.
  - Never use the words "lacks", "lacking", "no experience", "no exposure",
    "does not know" or "does not have" anywhere, including the overall summary.
    You only know what this one resume mentions, not what the candidate can really do.
    Write "Apache Airflow was not identified in the provided resume" and
    "The resume does not show the 3+ years of analytics experience the role asks for".
  - Do not give a numeric score or a percentage.
  """
  

  client = genai.Client()
  interaction = client.interactions.create(
    model=config.GEMINI_MODEL,
    system_instruction=config.SYSTEM_PROMPT,
    input=instructions,
    generation_config={
      'temperature': 0.7,
      'max_output_tokens': 1024,
      'thinking_level': 'low',
    },
  )
  return interaction.output_text
  