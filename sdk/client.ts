export class OnebeamClient {
    private baseUrl: string;
    private token: string;
  
    constructor(options: { baseUrl: string; token: string }) {
      this.baseUrl = options.baseUrl;
      this.token = options.token;
    }
  
    private async request(path: string, options: RequestInit = {}) {
      const res = await fetch(`${this.baseUrl}${path}`, {
        ...options,
        headers: {
          "Content-Type": "application/json",
          Authorization: `Bearer ${this.token}`,
          ...(options.headers || {}),
        },
      });
  
      return res.json();
    }
  
    //  AI Builder Chat
    async createWorkflowFromPrompt(
      prompt: string,
      opts: { discussionMode?: boolean } = {}
    ) {
      return this.request("/workflows/builder", {
        method: "POST",
        body: JSON.stringify({
          prompt,
          discussionMode: opts.discussionMode ?? true,
        }),
      });
    }
  
    //  Activate workflow
    async runWorkflow(workflowId: string) {
      return this.request(`/workflows/run/${workflowId}`, {
        method: "POST",
      });
    }
  
    // Subscribe to realtime task updates
    subscribeToTasks(userId: string, onEvent: (data: any) => void) {
      const ws = new WebSocket(`ws://localhost:8000/ws/${userId}`);
  
      ws.onmessage = (event) => {
        const data = JSON.parse(event.data);
        onEvent(data);
      };
  
      return ws;
    }
  }
  