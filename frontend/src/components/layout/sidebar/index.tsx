import {
    House,
    Bot,
    ListTodo,
    Calendar,
    ChartColumn,
    Settings
} from "lucide-react";

export default function Sidebar() {

    const items = [
        { icon: House, label: "Dashboard" },
        { icon: Bot, label: "AI" },
        { icon: ListTodo, label: "Tasks" },
        { icon: Calendar, label: "Calendar" },
        { icon: ChartColumn, label: "Analytics" },
        { icon: Settings, label: "Settings" },
    ];

    return (
        <aside className="w-24 border-r bg-white flex flex-col items-center py-8 gap-8">

            <div className="text-3xl">
                🌞
            </div>

            {items.map((item) => {

                const Icon = item.icon;

                return (

                    <button
                        key={item.label}
                        className="flex flex-col items-center gap-2 text-slate-500 hover:text-violet-600 transition"
                    >
                        <Icon size={24} />

                        <span className="text-xs">
                            {item.label}
                        </span>

                    </button>

                );

            })}

        </aside>
    );
}