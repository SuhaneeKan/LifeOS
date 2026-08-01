type Task = {
  id: number;
  title: string;
  priority: string;
  due_time?: string | null;
  status: string;
};

type Props = {
  task: Task;
  onClick?: () => void;
};

export default function TaskCard({ task, onClick }: Props) {
  const priorityColor = {
    High: "bg-red-100 text-red-700",
    Medium: "bg-yellow-100 text-yellow-700",
    Low: "bg-green-100 text-green-700",
  };

  return (
    <div
      onClick={onClick}
      className="cursor-pointer rounded-2xl border border-gray-200 bg-white p-4 transition hover:shadow-md"
    >
      <div className="flex items-start justify-between">
        <div>
          <h3 className="text-lg font-semibold">{task.title}</h3>

          <p className="mt-1 text-sm text-gray-500">
            {task.due_time
              ? `Due: ${task.due_time.slice(0, 5)}`
              : "No due time"}
          </p>
        </div>

        <span
          className={`rounded-full px-3 py-1 text-xs font-semibold ${
            priorityColor[
              task.priority as keyof typeof priorityColor
            ] ?? "bg-gray-100 text-gray-700"
          }`}
        >
          {task.priority}
        </span>
      </div>
    </div>
  );
}