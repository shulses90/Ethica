import { ChevronLeft, ChevronRight, LayoutDashboard, Settings } from 'lucide-react';
import UserDashboard from './UserDashboard';

interface SidebarProps {
    isOpen: boolean;
    setIsOpen: (isOpen: boolean) => void;
}

export default function Sidebar({ isOpen, setIsOpen }: SidebarProps) {
    return (
        <>
            {/* Toggle Button (Visible when closed) */}
            {!isOpen && (
                <button
                    onClick={() => setIsOpen(true)}
                    className="fixed left-4 top-24 z-50 p-3 bg-white/80 backdrop-blur-md shadow-lg rounded-full text-ethica-primary hover:bg-ethica-accent transition-all duration-300 border border-white/20"
                >
                    <ChevronRight size={20} />
                </button>
            )}

            {/* Sidebar Container */}
            <div
                className={`fixed inset-y-0 left-0 z-40 w-80 bg-white/60 backdrop-blur-xl border-r border-white/40 shadow-2xl transform transition-transform duration-300 ease-in-out ${isOpen ? 'translate-x-0' : '-translate-x-full'
                    }`}
            >
                <div className="flex flex-col h-full bg-gradient-to-b from-white/40 to-transparent">
                    {/* Header */}
                    <div className="p-4 flex items-center justify-between border-b border-white/20">
                        <div className="flex items-center gap-2">
                            <LayoutDashboard className="text-ethica-primary" size={20} />
                            <h2 className="font-semibold text-ethica-dark">Tableau de bord</h2>
                        </div>
                        <button
                            onClick={() => setIsOpen(false)}
                            className="p-2 hover:bg-black/5 rounded-full transition-colors"
                        >
                            <ChevronLeft size={20} className="text-gray-500" />
                        </button>
                    </div>

                    {/* Content */}
                    <div className="flex-1 overflow-y-auto p-4 space-y-6">
                        <UserDashboard />

                        {/* Settings Link Placeholder */}
                        <div className="flex items-center gap-3 p-3 rounded-xl hover:bg-white/40 cursor-pointer transition-colors text-gray-600">
                            <Settings size={18} />
                            <span className="text-sm font-medium">Paramètres</span>
                        </div>
                    </div>

                    {/* Footer */}
                    <div className="p-4 border-t border-white/20 text-xs text-center text-gray-500">
                        Ethica Bot v2.0
                    </div>
                </div>
            </div>

            {/* Overlay for mobile mainly, or just to focus */}
            {isOpen && (
                <div
                    className="fixed inset-0 bg-black/5 z-30 lg:hidden"
                    onClick={() => setIsOpen(false)}
                />
            )}
        </>
    );
}
