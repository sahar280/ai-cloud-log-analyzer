from google import genai

client = genai.Client()

filename = "ai_report.txt"

# 👉 Open file in append mode
with open(filename, "a") as output_file:

    with open("sample_logs.txt", "r") as f:
        logs = f.readlines()

    for log in logs:
        log = log.strip()

        if not log:
            continue

        prompt = f"""
You are a cloud infrastructure expert.

Analyze the following error log and respond in this structured format:

Cause:
(what is likely wrong)

Affected Service:
(which component is impacted)

Troubleshooting Steps:
1. Step one
2. Step two
3. Step three

Log:
{log}
"""

        response = client.models.generate_content(
            model="gemini-3-flash-preview",
            contents=prompt
        )

        output = f"""
============================================================
LOG: {log}

{response.text}

"""

        print(output)              # print on screen
        output_file.write(output) # ✅ write to file
