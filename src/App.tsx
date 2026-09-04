import { useState } from 'react';
import Header from './components/Header';
import ChatInterface from './components/ChatInterface';
import Sidebar from './components/Sidebar';

function App() {
    const [isSidebarOpen, setIsSidebarOpen] = useState(false);

    return (
        <div className="relative min-h-screen bg-gradient-to-br from-[#F5F7FA] to-[#E8ECF2] overflow-hidden flex flex-col font-sans">
            {/* Background Decor */}
            <div className="fixed top-0 left-0 w-full h-full overflow-hidden pointer-events-none z-0">
                <div className="absolute -top-[20%] -left-[10%] w-[50%] h-[50%] bg-ethica-primary/5 rounded-full blur-3xl animate-pulse" />
                <div className="absolute top-[40%] -right-[10%] w-[40%] h-[40%] bg-ethica-secondary/5 rounded-full blur-3xl animate-pulse delay-700" />
            </div>

            {/* Zen Mode: Header & Sidebar Hidden */}
            {/* <Header /> */}
            {/* <Sidebar isOpen={isSidebarOpen} setIsOpen={setIsSidebarOpen} /> */}

            <main className="flex-1 flex flex-col pt-4">
                <div className="flex-1 flex flex-col h-[calc(100vh-1rem)] relative z-10">

                    {/* Chat Area - Centered & Full Height */}
                    <div className="flex-1 flex justify-center w-full overflow-hidden p-4 md:p-6">
                        <div className="w-full max-w-5xl flex flex-col h-full bg-white/40 backdrop-blur-xl rounded-3xl shadow-2xl border border-white/50 overflow-hidden relative">
                            <ChatInterface />
                        </div>
                    </div>

                    {/* Footer / Integrations Link? (Optional, kept minimal for now) */}
                    <div className="text-center pb-2 text-xs text-gray-400">
                        Ethica Bot &copy; 2026 - Intelligence Écoféministe
                    </div>
                </div>
            </main>
        </div>
    );
}

export default App;
