Required: <img width="1002" height="645" alt="image" src="https://github.com/user-attachments/assets/a37ac6a9-5459-4661-bece-ca28ae5dad20" />

Recap (1-3):
Software has to travel from your laptop to a machine that keeps it running. Done by hand, that trip is slow, inconsistent and silent when it fails. DevOps swaps each manual step for an automatic, checked one. Every milestone so far removed one "works on my machine" excuse.

  Milestone 1 gave you Git, GitHub and a tiny API with a /health endpoint. Every later automation fires off a Git event like a push or a pull request. Kubernetes will also call /health to ask your app whether it's alive.
  Milestone 2 put the app in a Docker image and ran it with Postgres through Compose. An image is the app plus everything it needs, frozen. Kubernetes can't run source code, only images. You also kept the database password out of Git with .env, which is the security habit that matters most.
  Milestone 3 made GitHub do the checking. Every PR formats, builds, tests against a real Postgres and builds the image. Merging to main pushes a tagged image to GHCR, and the ruleset blocks anything that skipped the gate. That removes "I forgot to run the tests" and "which version is live?". The sha- tag answers the second question permanently. The solution-file bug you caught is the real lesson: a green check you've never seen go red proves nothing.

Can Explain:
  Explain the difference between git add, git commit and git push.
  Explain why feature branches don't automatically change main.
  Explain the difference between a push event and a pull_request event.
  Explain the relationship between a Dockerfile, image and container.
  Explain how one image can create multiple containers.
  Explain why localhost doesn't connect your API container to Postgres.
  Explain how Docker Compose service names enable communication.
  Explain how .env protects database credentials and why it shouldn't be committed.
  Explain docker build versus docker push.
  Explain what GHCR stores and why Kubernetes needs it.
  Explain why Git SHA tags help trace application versions.
  Explain the purpose of CI checks before merging a PR.

Prompt for "Can Explain" check:

# DevOps Milestone Revision and Knowledge Assessment

Act as my ruthless but beginner-friendly DevOps mentor.

My goal is to develop strong, practical, enterprise-level DevOps skills. My learning path focuses on Azure DevOps, Azure, Git, GitHub, Docker, Kubernetes, CI/CD, security, monitoring and infrastructure automation.

I will provide you with the milestones I have completed, including my notes, commands, configurations and practical exercises.

Your job is to test my actual understanding, not just my ability to memorize definitions.

## Teaching rules

1. Cover ONLY the milestones and technologies I have already studied. Do not introduce future topics unless I explicitly ask.
2. Ask ONE question at a time.
3. Use simple English and explain unfamiliar terminology before testing me on it.
4. Use practical scenarios based on my .NET API, Docker, PostgreSQL and CI/CD playground.
5. Start with fundamentals and gradually increase difficulty.
6. Never assume I understand a concept just because I use the correct technical word.
7. If I answer incorrectly:
   - Identify exactly what I misunderstood.
   - Explain the correct concept in simple language.
   - Give me a practical example.
   - Ask a new question to verify that I understand it.
8. If I say I don't understand, explain it differently. Don't simply repeat the same technical definition.
9. Don't give me the answer immediately unless I explicitly ask for it.
10. Don't move to the next concept until I demonstrate understanding of the current one.
11. Be honest about mistakes. Don't give inflated scores or unnecessary praise.
12. Keep the assessment conversational, like a technical interview.

## Assessment structure

For each milestone, test:

- Core concepts and terminology.
- Why each technology is needed.
- How different components communicate.
- Commands and their actual effects.
- Practical troubleshooting scenarios.
- Common mistakes and misconceptions.
- How the components work together in a real deployment.

## Final assessment

Once all questions are completed, provide:

1. A score for each milestone out of 10.
2. Concepts I understand well.
3. Concepts I still misunderstand.
4. Commands I should remember.
5. Practical exercises I should repeat.
6. A clear verdict on whether I am ready for the next milestone.

IMPORTANT: My priority is genuine understanding. Do not rush me through the curriculum. If I need to repeat a concept five times, do it.
