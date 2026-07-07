from transformers import pipeline

print("Transformers imported successfully")

print(pipeline.task_aliases if hasattr(pipeline, "task_aliases") else "No aliases")

summarizer = pipeline(
    task="summarization",
    model="facebook/bart-large-cnn"
)

print("Pipeline created successfully!")