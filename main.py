import os

TEXT = "Deploying Friday at 4:58 felt brave—until Maya renamed our honeymoon fund 'rollback snacks' at 5:03."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
