import type { Task } from "../types/task";

type Props = {
  task: Task | null;
  open: boolean;
  onClose: () => void;
};

export default function TaskDetailsDrawer({
  task,
  open,
  onClose,
}: Props) {
  return (
    <>
      {/* Overlay */}

      {open && (
        <div
          onClick={onClose}
          className="fixed inset-0 z-40 bg-black/30"
        />
      )}

      {/* Drawer */}

      <div
        className={`
          fixed right-0 top-0 z-50
          h-screen w-[420px]
          bg-white shadow-2xl
          transition-transform duration-300
          ${open ? "translate-x-0" : "translate-x-full"}
        `}
      >
        {task && (
          <div className="flex h-full flex-col p-8">

            <div className="mb-8 flex items-center justify-between">
              <h2 className="text-2xl font-bold">
                Task Details
              </h2>

              <button
                onClick={onClose}
                className="text-2xl"
              >
                ✕
              </button>
            </div>

            <h1 className="text-3xl font-bold">
              {task.title}
            </h1>

            <div className="mt-8 space-y-5">

              <div>
                <p className="text-sm text-gray-500">
                  Priority
                </p>

                <p>{task.priority}</p>
              </div>

              <div>
                <p className="text-sm text-gray-500">
                  Category
                </p>

                <p>{task.category}</p>
              </div>

              <div>
                <p className="text-sm text-gray-500">
                  Status
                </p>

                <p>{task.status}</p>
              </div>

              <div>
                <p className="text-sm text-gray-500">
                  Due Date
                </p>

                <p>{task.due_date ?? "No Due Date"}</p>
              </div>

              <div>
                <p className="text-sm text-gray-500">
                  Due Time
                </p>

                <p>{task.due_time ?? "No Due Time"}</p>
              </div>

            </div>
          </div>
        )}
      </div>
    </>
  );
}