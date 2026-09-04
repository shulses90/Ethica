/**
 * 🌿 Ethica Bot - AI Models Grid
 * Grille d'affichage des modèles IA disponibles avec scores éco
 */

import { aiModels } from '../data/integrations';
import { ArrowUpRight, Leaf } from 'lucide-react';

export default function IntegrationsGrid() {
    return (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
            {aiModels.map((model) => (
                <div
                    key={model.id}
                    className={`group relative bg-white rounded-2xl p-6 border transition-all duration-300 ${model.isPriority
                            ? 'border-ethica-secondary/50 shadow-md shadow-ethica-secondary/10'
                            : 'border-gray-100 hover:border-ethica-secondary/50'
                        } hover:shadow-lg hover:shadow-ethica-secondary/10`}
                >
                    {/* Badge priorité */}
                    {model.isPriority && (
                        <div className="absolute -top-2 -right-2 bg-ethica-primary text-white text-xs font-bold px-2 py-1 rounded-full flex items-center gap-1">
                            <Leaf className="w-3 h-3" />
                            Éco
                        </div>
                    )}

                    {/* Badge souverain */}
                    {model.isFrench && (
                        <div className="absolute top-4 right-4">
                            <span className="text-lg">🇫🇷</span>
                        </div>
                    )}

                    <div className="opacity-0 group-hover:opacity-100 transition-opacity absolute bottom-4 right-4">
                        <ArrowUpRight className="w-5 h-5 text-ethica-secondary" />
                    </div>

                    <div className="flex items-center mb-4">
                        <div className={`p-3 rounded-xl transition-colors duration-300 ${model.isFrench
                                ? 'bg-ethica-primary/10 text-ethica-primary group-hover:bg-ethica-primary group-hover:text-white'
                                : 'bg-gray-100 text-gray-600 group-hover:bg-ethica-secondary group-hover:text-white'
                            }`}>
                            <model.icon className="w-6 h-6" />
                        </div>
                        <div className="ml-4">
                            <h4 className="font-semibold text-gray-900 group-hover:text-ethica-primary transition-colors">
                                {model.name}
                            </h4>
                            <span className="text-xs text-gray-500">{model.provider}</span>
                        </div>
                    </div>

                    <p className="text-gray-600 text-sm mb-6 line-clamp-2">{model.description}</p>

                    {/* Scores */}
                    <div className="space-y-3 pt-4 border-t border-gray-50">
                        {/* Eco Score */}
                        <div>
                            <div className="flex justify-between text-xs mb-1">
                                <span className="text-gray-500">Score Éco</span>
                                <span className="font-semibold text-ethica-primary">{model.ecoScore}/100</span>
                            </div>
                            <div className="h-2 bg-gray-100 rounded-full overflow-hidden">
                                <div
                                    className="h-full bg-gradient-to-r from-ethica-primary to-ethica-secondary rounded-full transition-all"
                                    style={{ width: `${model.ecoScore}%` }}
                                />
                            </div>
                        </div>

                        {/* Price Score */}
                        <div>
                            <div className="flex justify-between text-xs mb-1">
                                <span className="text-gray-500">Score Prix</span>
                                <span className="font-semibold text-amber-600">{model.priceScore}/100</span>
                            </div>
                            <div className="h-2 bg-gray-100 rounded-full overflow-hidden">
                                <div
                                    className="h-full bg-gradient-to-r from-amber-400 to-amber-500 rounded-full transition-all"
                                    style={{ width: `${model.priceScore}%` }}
                                />
                            </div>
                        </div>

                        {/* CO2 Saved */}
                        <div className="flex items-center justify-between pt-2">
                            <span className="text-xs text-gray-500">CO₂ économisé vs GPT-4</span>
                            <span className="text-sm font-bold text-green-600">-{model.carbonSaved}</span>
                        </div>
                    </div>
                </div>
            ))}
        </div>
    );
}
