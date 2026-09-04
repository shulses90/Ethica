/**
 * 🌿 Ethica Bot - User Dashboard Component
 * Tableau de bord utilisateur avec métriques éco et chat
 */

import { useState, useEffect } from 'react';
import { Leaf, MessageCircle, Droplets, Cloud, Zap } from 'lucide-react';

interface UserStats {
    total_tokens: number;
    total_cost: number;
    message_count: number;
    session_active: boolean;
    active_seed_mode: string | null;
}

interface EcoMetrics {
    water_ml: number;
    co2_mg: number;
    renewable_percent: number;
}

export default function UserDashboard() {
    const [stats, setStats] = useState<UserStats | null>(null);
    const [ecoMetrics, setEcoMetrics] = useState<EcoMetrics>({
        water_ml: 0,
        co2_mg: 0,
        renewable_percent: 100,
    });
    const [tokenBudget] = useState(10.0); // 10€ budget mensuel
    const [loading, setLoading] = useState(true);

    // ID utilisateur (doit correspondre à celui du chat)
    const userId = 'user_123';

    useEffect(() => {
        const loadStats = async () => {
            setLoading(true);
            try {
                const response = await fetch(`http://localhost:8000/api/user/${userId}/usage`);
                const data = await response.json();

                setStats({
                    total_tokens: data.total_tokens,
                    total_cost: data.total_cost,
                    message_count: data.message_count,
                    session_active: data.session_active,
                    active_seed_mode: data.active_seed_mode,
                });

                if (data.impact) {
                    setEcoMetrics({
                        water_ml: data.impact.water_ml,
                        co2_mg: data.impact.carbon_g * 1000, // Conversion g -> mg pour l'affichage précis
                        renewable_percent: 100,
                    });
                }
            } catch (err) {
                console.error('Erreur chargement stats:', err);
                // Fallback simulation en cas d'erreur API (dev)
                setStats({
                    total_tokens: 0,
                    total_cost: 0,
                    message_count: 0,
                    session_active: false,
                    active_seed_mode: null,
                });
            } finally {
                setLoading(false);
            }
        };

        loadStats();

        // Listen for real-time impact updates
        const handleImpactUpdate = (e: any) => {
            const impact = e.detail;
            setEcoMetrics(prev => ({
                ...prev,
                water_ml: impact.water_ml,
                co2_mg: impact.carbon_g * 1000
            }));
        };

        window.addEventListener('ethica-impact-update', handleImpactUpdate);
        return () => window.removeEventListener('ethica-impact-update', handleImpactUpdate);
    }, []);

    const usagePercent = stats ? (stats.total_cost / tokenBudget) * 100 : 0;

    return (
        <div className="space-y-6">
            {/* Header supprimé car géré par la Sidebar */}

            {loading ? (
                <div className="flex items-center justify-center py-8">
                    <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-ethica-primary"></div>
                </div>
            ) : (
                <>
                    {/* Budget Tokens */}
                    <div className="mb-6">
                        <div className="flex justify-between items-center mb-2">
                            <span className="text-sm font-medium text-ethica-dark">Budget tokens</span>
                            <span className="text-sm text-gray-500">{stats?.total_cost.toFixed(2)}€ / {tokenBudget}€</span>
                        </div>
                        <div className="h-3 bg-ethica-accent rounded-full overflow-hidden">
                            <div
                                className="h-full bg-gradient-to-r from-ethica-primary to-ethica-secondary rounded-full transition-all duration-500"
                                style={{ width: `${Math.min(usagePercent, 100)}%` }}
                            />
                        </div>
                        <p className="text-xs text-gray-400 mt-1">
                            {(100 - usagePercent).toFixed(0)}% restant
                        </p>
                    </div>

                    {/* Stats Grid */}
                    <div className="grid grid-cols-3 gap-4 mb-6">
                        <div className="bg-ethica-light/50 rounded-xl p-4 text-center">
                            <MessageCircle className="w-5 h-5 text-ethica-primary mx-auto mb-2" />
                            <p className="text-2xl font-bold text-ethica-dark">{stats?.message_count}</p>
                            <p className="text-xs text-gray-500">Messages</p>
                        </div>
                        <div className="bg-ethica-light/50 rounded-xl p-4 text-center">
                            <Zap className="w-5 h-5 text-amber-500 mx-auto mb-2" />
                            <p className="text-2xl font-bold text-ethica-dark">{((stats?.total_tokens || 0) / 1000).toFixed(0)}k</p>
                            <p className="text-xs text-gray-500">Tokens</p>
                        </div>
                        <div className="bg-ethica-light/50 rounded-xl p-4 text-center">
                            <Leaf className="w-5 h-5 text-green-500 mx-auto mb-2" />
                            <p className="text-2xl font-bold text-ethica-dark">{ecoMetrics.renewable_percent}%</p>
                            <p className="text-xs text-gray-500">Renouvelable</p>
                        </div>
                    </div>

                    {/* Éco-Impact */}
                    <div className="bg-gradient-to-r from-ethica-primary/5 to-ethica-secondary/5 rounded-xl p-4">
                        <h3 className="text-sm font-semibold text-ethica-dark mb-3 flex items-center gap-2">
                            <span className="text-lg">🌱</span>
                            Impact écologique estimé
                        </h3>
                        <div className="grid grid-cols-2 gap-4">
                            <div className="flex items-center gap-3">
                                <div className="p-2 bg-blue-500/10 rounded-lg">
                                    <Droplets className="w-4 h-4 text-blue-500" />
                                </div>
                                <div>
                                    <p className="text-sm font-medium text-ethica-dark">{(ecoMetrics.water_ml / 1000).toFixed(2)}L</p>
                                    <p className="text-xs text-gray-500">Eau utilisée</p>
                                </div>
                            </div>
                            <div className="flex items-center gap-3">
                                <div className="p-2 bg-gray-500/10 rounded-lg">
                                    <Cloud className="w-4 h-4 text-gray-500" />
                                </div>
                                <div>
                                    <p className="text-sm font-medium text-ethica-dark">{(ecoMetrics.co2_mg / 1000).toFixed(1)}g</p>
                                    <p className="text-xs text-gray-500">CO₂ émis</p>
                                </div>
                            </div>
                        </div>
                    </div>

                    {/* Seed Mode Active */}
                    {stats?.active_seed_mode && (
                        <div className="mt-4 p-3 bg-ethica-accent/50 rounded-lg border border-ethica-secondary/30">
                            <p className="text-sm text-ethica-dark">
                                <span className="font-medium">Mode actif :</span> {stats.active_seed_mode}
                            </p>
                        </div>
                    )}
                </>
            )}
        </div>
    );
}
