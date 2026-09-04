import { Leaf, Menu } from 'lucide-react';

export default function Header() {
    return (
        <header className="fixed w-full bg-ethica-dark/80 backdrop-blur-md text-ethica-light z-50 border-b border-white/10 shadow-sm">
            <div className="container mx-auto px-6 py-4 flex justify-between items-center">
                <div className="flex items-center space-x-3">
                    <div className="p-2 bg-ethica-primary/20 rounded-full">
                        <Leaf className="w-6 h-6 text-ethica-secondary" />
                    </div>
                    <span className="text-xl font-bold tracking-tight">Ethica<span className="font-light text-ethica-secondary">Clawdbot</span></span>
                </div>

                <nav className="hidden md:flex space-x-8 text-sm font-medium opacity-90">
                    <a href="#" className="hover:text-ethica-secondary transition-colors">Integrations</a>
                    <a href="#" className="hover:text-ethica-secondary transition-colors">Impact</a>
                    <a href="#" className="hover:text-ethica-secondary transition-colors">Manifesto</a>
                </nav>

                <div className="flex items-center space-x-4">
                    <div className="hidden md:flex flex-col items-end text-xs text-ethica-secondary/80">
                        <span>System Status</span>
                        <span className="flex items-center gap-1 text-ethica-accent"><span className="w-2 h-2 rounded-full bg-green-500 animate-pulse"></span> 100% Renewable</span>
                    </div>
                    <button className="md:hidden p-2">
                        <Menu className="w-6 h-6" />
                    </button>
                </div>
            </div>
        </header>
    );
}
