/**
 * 🌿 Ethica Bot - AI Models Data
 * Liste des modèles IA disponibles avec métriques éco
 */

import { Sparkles, Zap, Brain, Cloud, Code, Globe } from 'lucide-react';
import type { LucideIcon } from 'lucide-react';

export interface AIModel {
    id: string;
    name: string;
    provider: string;
    icon: LucideIcon;
    category: string;
    description: string;
    ecoScore: number;       // 0-100, plus haut = plus éco
    priceScore: number;     // 0-100, plus haut = moins cher
    carbonSaved: string;    // CO2 évité vs GPT-4
    isFrench: boolean;      // Souveraineté française
    isPriority: boolean;    // Priorité dans le routing éco
}

export const aiModels: AIModel[] = [
    {
        id: 'mistral-small',
        name: 'Mistral Small',
        provider: 'Mistral AI 🇫🇷',
        icon: Sparkles,
        category: 'Souverain',
        description: 'Modèle français rapide et économique. Idéal pour les conversations quotidiennes.',
        ecoScore: 95,
        priceScore: 98,
        carbonSaved: '85%',
        isFrench: true,
        isPriority: true,
    },
    {
        id: 'mistral-medium',
        name: 'Mistral Medium',
        provider: 'Mistral AI 🇫🇷',
        icon: Brain,
        category: 'Souverain',
        description: 'Équilibre parfait qualité/coût. Recommandé pour analyses et rédaction.',
        ecoScore: 85,
        priceScore: 85,
        carbonSaved: '70%',
        isFrench: true,
        isPriority: true,
    },
    {
        id: 'mistral-large',
        name: 'Mistral Large',
        provider: 'Mistral AI 🇫🇷',
        icon: Zap,
        category: 'Souverain',
        description: 'Performance maximale française. Pour tâches complexes et créatives.',
        ecoScore: 70,
        priceScore: 60,
        carbonSaved: '45%',
        isFrench: true,
        isPriority: false,
    },
    {
        id: 'gemini-flash',
        name: 'Gemini Flash',
        provider: 'Google',
        icon: Zap,
        category: 'Économique',
        description: 'Ultra-rapide et très économique. Parfait pour requêtes simples.',
        ecoScore: 92,
        priceScore: 99,
        carbonSaved: '88%',
        isFrench: false,
        isPriority: true,
    },
    {
        id: 'gpt-4o-mini',
        name: 'GPT-4o Mini',
        provider: 'OpenAI',
        icon: Cloud,
        category: 'Polyvalent',
        description: 'Version optimisée de GPT-4. Bon rapport qualité/prix.',
        ecoScore: 80,
        priceScore: 90,
        carbonSaved: '75%',
        isFrench: false,
        isPriority: false,
    },
    {
        id: 'claude-haiku',
        name: 'Claude Haiku',
        provider: 'Anthropic',
        icon: Sparkles,
        category: 'Rapide',
        description: 'Réponses concises et rapides. Idéal pour assistance quotidienne.',
        ecoScore: 82,
        priceScore: 88,
        carbonSaved: '72%',
        isFrench: false,
        isPriority: false,
    },
    {
        id: 'qwen-72b',
        name: 'Qwen 72B',
        provider: 'Alibaba',
        icon: Globe,
        category: 'Alternative',
        description: 'Modèle open-source puissant. Bonne alternative diversifiée.',
        ecoScore: 75,
        priceScore: 78,
        carbonSaved: '55%',
        isFrench: false,
        isPriority: false,
    },
    {
        id: 'codestral',
        name: 'Codestral',
        provider: 'Mistral AI 🇫🇷',
        icon: Code,
        category: 'Code',
        description: 'Spécialisé code et programmation. Excellence française.',
        ecoScore: 78,
        priceScore: 82,
        carbonSaved: '60%',
        isFrench: true,
        isPriority: false,
    },
];
