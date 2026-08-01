import { ReactNode } from "react";

import Sidebar from "@/components/layout/sidebar";
import Topbar from "@/components/layout/topbar";
import PageContainer from "@/components/layout/page-container";

type Props = {

    children: ReactNode;

};

export default function AppLayout({

    children,

}: Props) {

    return (

        <div className="h-screen flex">

            <Sidebar />

            <div className="flex flex-col flex-1">

                <Topbar />

                <PageContainer>

                    {children}

                </PageContainer>

            </div>

        </div>

    );

}