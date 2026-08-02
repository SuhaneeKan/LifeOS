import { useEffect, useState } from "react";
import type { Task } from "../types/task";
import { useUpdateTask } from "../hooks/useTasks";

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
  const [editedTask, setEditedTask] = useState<Task | null>(null);
  const updateTask = useUpdateTask();

  useEffect(() => {
    setEditedTask(task);
  }, [task]);

  async function handleSave() {
    if (!editedTask) return;

    updateTask.mutate(
      {
        id: editedTask.id,
        task: editedTask,
      },
      {
        onSuccess: () => {
          onClose();
        },
      }
    );
  }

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
        {editedTask && (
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

            {/* Title */}
            <div className="space-y-2">
              <label className="text-sm font-medium text-gray-500">
                Title
              </label>

              <input
                value={editedTask.title}
                onChange={(e) =>
                  setEditedTask({
                    ...editedTask,
                    title: e.target.value,
                  })
                }
                className="w-full rounded-xl border p-3 outline-none focus:border-violet-500"
              />
            </div>

            {/* Read Only Fields */}
            <div className="mt-8 space-y-5">
              <div>
                <p className="text-sm text-gray-500">
                  Priority
                </p>

                <p>{editedTask.priority}</p>
              </div>

              <div>
                <p className="text-sm text-gray-500">
                  Category
                </p>

                <p>{editedTask.category}</p>
              </div>

              <div>
                <p className="text-sm text-gray-500">
                  Status
                </p>

                <p>{editedTask.status}</p>
              </div>

              <div>
                <p className="text-sm text-gray-500">
                  Due Date
                </p>

                <p>{editedTask.due_date ?? "No Due Date"}</p>
              </div>

              <div>
                <p className="text-sm text-gray-500">
                  Due Time
                </p>

                <p>{editedTask.due_time ?? "No Due Time"}</p>
              </div>
            </div>

            {/* Save Button */}
            <div className="mt-auto pt-8">
              <button
                onClick={handleSave}
                disabled={updateTask.isPending}
                className="w-full rounded-xl bg-violet-600 py-3 font-semibold text-white transition hover:bg-violet-700 disabled:opacity-50"
              >
                {updateTask.isPending
                  ? "Saving..."
                  : "💾 Save Changes"}
              </button>
            </div>
          </div>
        )}
      </div>
    </>
  );
}