import { OnebeamClient } from "./client";

const client = new OnebeamClient({
  baseUrl: "http://localhost:8000",
  token: "YOUR_TOKEN",
});

async function demo() {
  // Preview workflow
  const preview = await client.createWorkflowFromPrompt(
    "When a task is overdue mark it as urgent",
    { discussionMode: true }
  );

  console.log("Preview:", preview);

  // Create workflow
  const applied = await client.createWorkflowFromPrompt(
    "When a task is overdue mark it as urgent",
    { discussionMode: false }
  );

  const workflowId = applied.workflowId;

  // Run workflow
  await client.runWorkflow(workflowId);

  // Subscribe realtime
  client.subscribeToTasks("USER_ID", (event) => {
    console.log("Realtime update:", event);
  });
}

demo();
