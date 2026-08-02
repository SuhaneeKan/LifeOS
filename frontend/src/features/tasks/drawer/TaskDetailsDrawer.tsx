import { useEffect, useState } from "react";
import type { Task } from "../types/task";
import {
  useUpdateTask,
  useDeleteTask,
} from "../hooks/useTasks";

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
  const deleteTask = useDeleteTask();

  useEffect(() => {
    setEditedTask(task);
  }, [task]);

async function handleSave() {
  console.log("🔥 Save clicked");
  console.log("task:", task);
  console.log("editedTask:", editedTask);

  if (!editedTask || !task) {
    console.log("❌ Missing task or editedTask");
    return;
  }

  updateTask.mutate(
    {
      currentTask: task,
      editedTask: editedTask,
    },
    {
      onSuccess: () => {
        console.log("✅ Success");
        onClose();
      },
      onError: (error) => {
        console.error("❌ Mutation failed", error);
      },
    }
  );
}
  function handleDelete() {
  if (!editedTask) return;

  const confirmed = window.confirm(
    "Are you sure you want to delete this task?"
  );

  if (!confirmed) return;

  deleteTask.mutate(editedTask.id, {
    onSuccess: () => {
      onClose();
    },
  });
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
          <div className="flex h-full flex-col">
            {/* Scrollable Content */}
            <div className="flex-1 overflow-y-auto p-8">
              {/* Header */}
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

              {/* Editable Fields */}
              <div className="mt-8 space-y-6">
                {/* Description */}
                <div className="space-y-2">
                  <label className="text-sm font-medium text-gray-500">
                    Description
                  </label>

                  <textarea
                    rows={4}
                    value={editedTask.description}
                    onChange={(e) =>
                      setEditedTask({
                        ...editedTask,
                        description: e.target.value,
                      })
                    }
                    className="w-full resize-none rounded-xl border p-3 outline-none focus:border-violet-500"
                  />
                </div>

                {/* Priority */}
                <div>
                  <p className="mb-2 text-sm text-gray-500">
                    Priority
                  </p>

                  <select
                    value={editedTask.priority}
                    onChange={(e) =>
                      setEditedTask({
                        ...editedTask,
                        priority: e.target.value as Task["priority"],
                      })
                    }
                    className="w-full rounded-xl border p-3"
                  >
                    <option>High</option>
                    <option>Medium</option>
                    <option>Low</option>
                  </select>
                </div>

                {/* Category */}
                <div>
                  <p className="mb-2 text-sm text-gray-500">
                    Category
                  </p>

                  <select
                    value={editedTask.category}
                    onChange={(e) =>
                      setEditedTask({
                        ...editedTask,
                        category: e.target.value,
                      })
                    }
                    className="w-full rounded-xl border p-3"
                  >
                    <option>General</option>
                    <option>College</option>
                    <option>Work</option>
                    <option>Finance</option>
                    <option>Health</option>
                    <option>Personal</option>
                    <option>Shopping</option>
                  </select>
                </div>

                {/* Status */}
                <div>
                  <p className="mb-2 text-sm text-gray-500">
                    Status
                  </p>

                  <select
                    value={editedTask.status}
                    onChange={(e) =>
                      setEditedTask({
                        ...editedTask,
                        status: e.target.value as Task["status"],
                      })
                    }
                    className="w-full rounded-xl border p-3"
                  >
                    <option>To Do</option>
                    <option>Doing</option>
                    <option>Done</option>
                  </select>
                </div>

                {/* Due Date */}
                <div>
                  <p className="mb-2 text-sm text-gray-500">
                    Due Date
                  </p>

                  <input
                    type="date"
                    value={editedTask.due_date ?? ""}
                    onChange={(e) =>
                      setEditedTask({
                        ...editedTask,
                        due_date: e.target.value || null,
                      })
                    }
                    className="w-full rounded-xl border p-3"
                  />
                </div>

                {/* Due Time */}
                <div>
                  <p className="mb-2 text-sm text-gray-500">
                    Due Time
                  </p>

                  <input
                    type="time"
                    value={editedTask.due_time?.slice(0, 5) ?? ""}
                    onChange={(e) =>
                      setEditedTask({
                        ...editedTask,
                        due_time: e.target.value || null,
                      })
                    }
                    className="w-full rounded-xl border p-3"
                  />
                </div>
              </div>
            </div>

            {/* Fixed Footer */}
            <div className="border-t bg-white p-6">
              <div className="flex gap-3">
                <button
                  onClick={handleDelete}
                  disabled={deleteTask.isPending}
                  className="rounded-xl border border-red-500 px-5 py-3 font-semibold text-red-600 transition hover:bg-red-50"
                >
                  🗑 Delete
                </button>

                <button
                  onClick={handleSave}
                  disabled={updateTask.isPending}
                  className="flex-1 rounded-xl bg-violet-600 py-3 font-semibold text-white transition hover:bg-violet-700 disabled:opacity-50"
                >
                  {updateTask.isPending
                    ? "Saving..."
                    : "💾 Save Changes"}
                </button>
              </div>
            </div>
          </div>
        )}
      </div>
    </>
  );
}