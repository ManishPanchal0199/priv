import os
import random
import subprocess
from datetime import datetime, timedelta

DAYS_BACK = 365          # How many days back to populate
MAX_COMMITS_PER_DAY = 4  # Max commits on active days
SKIP_PROBABILITY = 0.25  # 25% chance to leave a day empty for a natural pattern

end_date = datetime.now()
start_date = end_date - timedelta(days=DAYS_BACK)
current_date = start_date

while current_date <= end_date:
    if random.random() > SKIP_PROBABILITY:
        commits_today = random.randint(1, MAX_COMMITS_PER_DAY)
        for i in range(commits_today):
            commit_time = current_date.replace(
                hour=random.randint(9, 22),
                minute=random.randint(0, 59),
                second=random.randint(0, 59),
            )
            iso_date = commit_time.strftime("%Y-%m-%dT%H:%M:%S")

            with open("activity.log", "a") as f:
                f.write(f"Update {iso_date} #{i + 1}\n")

            env = os.environ.copy()
            env["GIT_AUTHOR_DATE"] = iso_date
            env["GIT_COMMITTER_DATE"] = iso_date

            subprocess.run(["git", "add", "activity.log"], check=True)
            subprocess.run(
                ["git", "commit", "-m", f"chore: update {iso_date}"],
                env=env,
                stdout=subprocess.DEVNULL,
                check=True,
            )
    current_date += timedelta(days=1)

print("Done generating commits.")
