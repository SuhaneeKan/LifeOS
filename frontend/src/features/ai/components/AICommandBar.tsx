import { useState } from "react";
import { useQueryClient } from "@tanstack/react-query";
import { api } from "@/services/api/client";

export default function AICommandBar() {
  const [message, setMessage] = useState("");
  const [loading, setLoading] = useState(false);

  const queryClient = useQueryClient();

  async function handleSubmit() {
    if (!message.trim()) return;

    setLoading(true);

    try {
      const res = await api.post("/ai/chat", {
        message,
      });

      console.log(res.data);

      alert(res.data.response.message);

      setMessage("");

      // Refresh dashboard
      await queryClient.invalidateQueries({
        queryKey: ["todayTasks"],
      });

    } catch (err: any) {
      console.error(err);

      if (err.response) {
        console.log("Backend Error:", err.response.data);
        alert(JSON.stringify(err.response.data, null, 2));
      } else {
        alert(err.message);
      }
    }

    setLoading(false);
  }

  return (
    <div className="rounded-3xl bg-white shadow-lg p-6">
      <input
        value={message}
        onChange={(e) => setMessage(e.target.value)}
        onKeyDown={(e) => {
          if (e.key === "Enter") handleSubmit();
        }}
        placeholder="Ask LifeOS..."
        className="w-full rounded-xl border p-4 outline-none"
      />

      <button
        onClick={handleSubmit}
        disabled={loading}
        className="mt-4 rounded-xl bg-violet-600 px-5 py-3 text-white"
      >
        {loading ? "Thinking..." : "Send"}
      </button>
    </div>
  );
}