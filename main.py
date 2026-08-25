from src.pipelines.pipeline import run_research_pipeline


topic = "The impact of AI on the job market in 2026"

result = run_research_pipeline(topic)

print("\n" + "=" * 50)
print("PIPELINE COMPLETED")
print("=" * 50)

print("\nFinal Report:")
print(result["report"])

print("\nCritic Feedback:")
print(result["feedback"])