import { Droplets, CloudFog } from 'lucide-react';

export default function EcoDashboard() {
    return (
        <div className="bg-white/5 backdrop-blur-md rounded-2xl p-6 border border-white/10 shadow-xl">
            <h3 className="text-xl font-semibold mb-6 text-ethica-light">Real-time Impact Tracker</h3>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                {/* Carbon  */}
                <div className="bg-ethica-dark/50 rounded-xl p-5 border border-ethica-primary/20 relative overflow-hidden group">
                    <div className="absolute top-0 right-0 p-4 opacity-10 group-hover:opacity-20 transition-opacity">
                        <CloudFog className="w-24 h-24" />
                    </div>
                    <div className="flex items-start justify-between mb-4">
                        <div>
                            <p className="text-ethica-secondary text-sm font-medium mb-1">Carbon Avoided</p>
                            <h4 className="text-3xl font-bold text-white">1,245 <span className="text-lg font-normal text-white/60">kg</span></h4>
                        </div>
                        <div className="p-2 bg-green-500/10 rounded-lg text-green-400">
                            <CloudFog className="w-6 h-6" />
                        </div>
                    </div>
                    <div className="w-full bg-white/10 h-2 rounded-full overflow-hidden">
                        <div className="bg-gradient-to-r from-ethica-secondary to-green-400 h-full w-[75%] rounded-full"></div>
                    </div>
                    <p className="text-xs text-white/40 mt-3">Equivalent to planting 56 trees this month.</p>
                </div>

                {/* Water */}
                <div className="bg-ethica-dark/50 rounded-xl p-5 border border-ethica-primary/20 relative overflow-hidden group">
                    <div className="absolute top-0 right-0 p-4 opacity-10 group-hover:opacity-20 transition-opacity">
                        <Droplets className="w-24 h-24" />
                    </div>
                    <div className="flex items-start justify-between mb-4">
                        <div>
                            <p className="text-blue-400 text-sm font-medium mb-1">Water Saved</p>
                            <h4 className="text-3xl font-bold text-white">8,902 <span className="text-lg font-normal text-white/60">L</span></h4>
                        </div>
                        <div className="p-2 bg-blue-500/10 rounded-lg text-blue-400">
                            <Droplets className="w-6 h-6" />
                        </div>
                    </div>
                    <div className="w-full bg-white/10 h-2 rounded-full overflow-hidden">
                        <div className="bg-gradient-to-r from-blue-400 to-blue-600 h-full w-[60%] rounded-full"></div>
                    </div>
                    <p className="text-xs text-white/40 mt-3">Saved through optimized server cooling.</p>
                </div>
            </div>
        </div>
    );
}
