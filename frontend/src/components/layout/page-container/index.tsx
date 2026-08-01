import { ReactNode } from "react";

type Props = {

    children: ReactNode;

};

export default function PageContainer({

    children

}: Props) {

    return (

        <main className="flex-1 p-10 bg-slate-100 overflow-auto">

            {children}

        </main>

    );

}