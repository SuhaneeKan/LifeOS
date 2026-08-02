import TaskCard from "@/features/tasks/components/TaskCard";
import type { Task } from "@/features/tasks/types/task";

type InfoCardProps = {
  title: string;
  icon: string;
  tasks: Task[];
  onTaskClick: (task: Task) => void;
};

export default function InfoCard({
  title,
  icon,
  tasks,
  onTaskClick,
}: InfoCardProps) {
  return (
    <div className="rounded-3xl bg-white p-6 shadow-lg">

      <div className="mb-5 flex items-center gap-3">
        <span className="text-3xl">{icon}</span>

        <h2 className="text-xl font-bold">
          {title}
        </h2>
      </div>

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
              onClick={() => onTaskClick(task)}
            />
          ))}
        </div>
      )}
    </div>
  );
}