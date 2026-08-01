import TaskCard from "@/features/tasks/components/TaskCard";

type Task = {
  id: number;
  title: string;
  priority: string;
  due_time?: string | null;
  status?: string;
};

type InfoCardProps = {
  title: string;
  icon: string;
  tasks: Task[];
};

export default function InfoCard({
  title,
  icon,
  tasks,
}: InfoCardProps) {
  return (
    <div className="rounded-3xl bg-white p-6 shadow-lg">
      {/* Header */}

      <div className="mb-5 flex items-center gap-3">
        <span className="text-3xl">{icon}</span>

        <h2 className="text-xl font-bold">{title}</h2>
      </div>

      {/* Body */}

      {tasks.length === 0 ? (
        <p className="text-gray-500">
          Nothing here yet 🎉
        </p>
      ) : (
        <div className="space-y-3">
          {tasks.map((task) => (
            <TaskCard
              key={task.id}
              task={task}
              onClick={() => console.log(task)}
            />
          ))}
        </div>
      )}
    </div>
  );
}