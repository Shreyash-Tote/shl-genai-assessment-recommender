from recommender import recommend

job_description = """
We are hiring a backend developer with strong Java skills,
object-oriented programming knowledge, and problem-solving ability.
"""

results = recommend(job_description)

print("\nRecommended Assessments:\n")
for r in results:
    print(f"- {r['assessment_name']} ({r['test_type']})")
    print(f"  Skills: {', '.join(r['skills'])}")
    print(f"  Reason: {r['reason']}\n")
