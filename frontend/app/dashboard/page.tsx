
import Sidebar from "../components/Sidebar";
import Navbar from  "../components/Navbar";
import ResearchForm from "../components/research/Researchform";

export default function Home() {
  return (
    <div className="flex min-h-screen bg-[#0B1018]">

      <Sidebar />

      <div className="flex min-w-0 flex-1 flex-col">

        <Navbar />

        <main className="flex-1 p-8">


          {/* Revenue chart */}
          <ResearchForm/>
       

        </main>
      </div>
    </div>
  );
}
