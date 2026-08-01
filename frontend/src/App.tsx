import AppLayout from "@/app/layouts/AppLayout";
import AICommandBar from "@/features/ai/components/AICommandBar";
import InfoCard from "@/components/dashboard/InfoCard";
import { useTodayTasks } from "@/features/dashboard/hooks/useTodayTasks";

export default function App() {
    const {
    data: todayTasks = [],
    isLoading,
    error,
  } = useTodayTasks();

  console.log("📦 App Data:", todayTasks);
  console.log("⏳ Loading:", isLoading);
  console.log("❌ Error:", error);
  console.log("Today Tasks:", todayTasks);

  return (
    <AppLayout>
      <div className="space-y-8">
        <AICommandBar />

        <InfoCard
          title="Today's Priorities"
          icon="🔥"
          tasks={todayTasks}
        />
      </div>
    </AppLayout>
  );
}