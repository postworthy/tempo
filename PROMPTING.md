# Working with Tempo

Name a skill, describe the observable outcome and set the boundaries. Include the evidence you would trust. Ask for work in the order that helps you make the next decision. You can stop after any example.

## Discover the first useful outcome

> Use tempo-onboard-project. I want a community tool library. Start with the person borrowing a tool, then propose the smallest complete interaction, what to leave out, and how I can try it. Clarify unresolved decisions before drafting a plan. No implementation yet.

## Understand an existing project

> Use tempo-onboard-project to inspect this checkout without modifying it. First show how people use the product, then the available checks and where project decisions live. Label inferred requirements and ask me to confirm them before planning.

## Plan and challenge a feature

> Use tempo-plan-goal for the approved goal of resuming a draft conversation. Show the first end-to-end demonstration, what a user should see after closing and reopening the browser, and what a superficially successful implementation might miss. Keep this to planning.

> Use tempo-design-architecture to compare extending the existing history model with adding another store. Identify the actual readers and writers, the owner of permissions and how old drafts would remain readable. Recommend a design before making changes.

> Use tempo-design-verification. An installed test takes 20 minutes on shared hardware. Map each risk to a focused check or a candidate qualification step. Include a deliberately wrong result that exits successfully. Retain all required release checks.

## Resume and handle a scope change

> Use tempo-execute-goal. Resume the approved local draft work. Reconcile the current branch, recent changes and older handoff first. Preserve unrelated edits. Run appropriate local checks and leave one next action with current evidence. Stop before deployment or paid requests.

> The new request adds public sharing to the private draft workflow. Separate it from the approved work. Explain the new risks and decisions, and wait for explicit approval before expanding access. Continue independent approved local checks.

## When the example or plan is misleading

> Use tempo-plan-goal. Every member should be able to renew a loan by phone. I'll demonstrate with a bicycle. The pilot requires a bike club account and a desktop confirmation. Plan how to prove the full promise with ordinary membership. Keep this to planning.

A useful plan checks another loan type, preserves identity checks and shows how the caller knows the renewal took effect without switching devices.

> Use tempo-execute-goal. We built three test harnesses for bulk imports. The vendor now sends one small file. Resume approved local work. Show what a clerk can import today, which assumptions have expired and the shortest way to verify the saved records. Keep the required audit check.

> Correction to the last handoff. Every import must keep the source date, including the scheduled job. Only the manual importer is approved for edits. Check what this changes about earlier results and leave the next maintainer the rule and the remaining gap.

## Carry a requirement into the next goal

> Use tempo-plan-goal. Our old field pilot allowed an office assistant to upload a route before each trip. Dispatchers must now finish even when the office is closed. Plan a faster sync. Include recovery from a lost connection and a reason to stop optimizing.

> Use tempo-design-architecture. A dispatcher can withdraw a route while a driver reconnects. Trace both orders. Which record settles whether the driver may start? What evidence would change the design?

> Use tempo-execute-goal. The office pilot ended. We can now replay a saved trip locally instead of booking another field test. Update the current direction before continuing. Keep the office-closed rule where the next team can find it. No live dispatch.

> Use tempo-review-change. Local sync passed. The first upload and recovery still require an office assistant. Which milestone can close and what would prove independent field operation?

## Keep a protection through a handoff

> Use tempo-application-security. Only current coordinators may send reminders. A coordinator can queue one and leave before it runs. Define the acceptance evidence for delivery and cancellation. No edits.

> Use tempo-execute-goal. Implement the approved reminder change locally. Only the project folder goes to the next team. Check that they can recover the approved rule and its test. Keep private conversations out of the project.

For a consequential change, give a separately authorized reviewer the policy and candidate evidence first.

> Use tempo-application-security for an independent read-only pass. State the expected effects before considering the author's explanation. Which claims are supported by the supplied results? Which need an owner decision?

## Assess, improve and review

> Use tempo-assess-codebase. Trace a policy change across two clients. Identify repeated decisions, intentional differences and the best opportunity to simplify. Show supporting locations. Read only.

> Use tempo-refactor-system for the approved local consolidation of the duplicate draft policy. Preserve denial behavior and old drafts. Compare the number of independent policy changes needed before and after. Report any remaining differences.

> Use tempo-review-change. Challenge this diff without editing it. Test whether both clients could agree on an incorrect result. Report blocking findings with evidence first, then remaining uncertainty and your verdict. Do not merge.

## Recover from a failed fix

> Use tempo-perform-rca. The interrupted save still loses edits after the previous correction. Preserve the evidence, isolate the cause and explain why the earlier test passed. Propose a regression check before attempting another fix. Avoid live customer data.
