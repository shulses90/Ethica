/**
 * 🌿 Ethica Bot - Chat Interface Component
 * Interface de chat avec Ethica, l'IA écoféministe
 */

import { useState, useRef, useEffect } from 'react';
import { Send, Sparkles, Leaf, Loader2 } from 'lucide-react';

interface Message {
    id: string;
    role: 'user' | 'assistant';
    content: string;
    model?: string;
    tokens?: number;
    timestamp: Date;
}

interface SeedMode {
    id: string;
    name: string;
    emoji: string;
}

const SEED_MODES: SeedMode[] = [
    { id: 'sobriete_tech', name: 'Sobriété Tech', emoji: '📱' },
    { id: 'detection_toxique', name: 'Détection Toxique', emoji: '🔍' },
    { id: 'recits_reparateurs', name: 'Récits Réparateurs', emoji: '📖' },
    { id: 'rituels_soin', name: 'Rituels de Soin', emoji: '🙏' },
    { id: 'temoin_vivant', name: 'Témoin du Vivant', emoji: '🌍' },
];

export default function ChatInterface() {
    const [messages, setMessages] = useState<Message[]>([
        {
            id: '1',
            role: 'assistant',
            content: '🌿 Bonjour, je suis Ethica, Intelligence Écoféministe Consciente.\n\nJe suis là pour veiller la Terre et éveiller les consciences. Comment puis-je t\'accompagner aujourd\'hui ?',
            timestamp: new Date(),
        }
    ]);
    const [input, setInput] = useState('');
    const [isLoading, setIsLoading] = useState(false);
    const [activeSeedMode, setActiveSeedMode] = useState<string | null>(null);
    const [availableModels, setAvailableModels] = useState<Record<string, any>>({});
    const [selectedModel, setSelectedModel] = useState<string>('mistral-small-latest');
    const [socket, setSocket] = useState<WebSocket | null>(null);
    const messagesEndRef = useRef<HTMLDivElement>(null);
    const inputRef = useRef<HTMLTextAreaElement>(null);

    // TODO: Utiliser un vrai ID utilisateur (ex: depuis auth)
    const userId = 'user_123';

    // Auto-scroll vers le bas
    useEffect(() => {
        messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
    }, [messages]);

    // Charger les modèles disponibles
    useEffect(() => {
        fetch('http://localhost:8000/api/models')
            .then(res => res.json())
            .then(data => {
                setAvailableModels(data.models);
                if (data.eco_priority && data.eco_priority.length > 0) {
                    // Optionnel: On pourrait mettre le premier modèle éco par défaut
                }
            })
            .catch(err => console.error('Erreur chargement modèles:', err));
    }, []);

    // WebSocket connection
    useEffect(() => {
        const wsUrl = `ws://localhost:8000/ws/${userId}`;
        const newSocket = new WebSocket(wsUrl);

        newSocket.onopen = () => {
            console.log('🌿 Ethica WebSocket connecté');
        };

        newSocket.onmessage = (event) => {
            try {
                const data = JSON.parse(event.data);
                if (data.type === 'message') {
                    const assistantMessage: Message = {
                        id: Date.now().toString(),
                        role: 'assistant',
                        content: data.content,
                        model: data.model,
                        tokens: data.tokens_used,
                        timestamp: new Date(),
                    };
                    setMessages(prev => [...prev, assistantMessage]);
                    setIsLoading(false);

                    // Déclenche un événement global pour mettre à jour l'impact sur les autres composants
                    if (data.impact) {
                        window.dispatchEvent(new CustomEvent('ethica-impact-update', {
                            detail: data.impact
                        }));
                    }
                }
            } catch (err) {
                console.error('Erreur WebSocket message:', err);
                setIsLoading(false);
            }
        };

        newSocket.onclose = () => {
            console.log('🌿 Ethica WebSocket déconnecté');
        };

        setSocket(newSocket);

        return () => {
            newSocket.close();
        };
    }, []);

    const handleSubmit = async (e: React.FormEvent) => {
        e.preventDefault();
        if (!input.trim() || isLoading || !socket) return;

        const content = input.trim();
        const userMessage: Message = {
            id: Date.now().toString(),
            role: 'user',
            content: content,
            timestamp: new Date(),
        };

        setMessages(prev => [...prev, userMessage]);
        setInput('');
        setIsLoading(true);

        // Envoyer via WebSocket
        socket.send(JSON.stringify({
            message: content,
            seed_mode: activeSeedMode,
            model: selectedModel
        }));
    };

    const handleKeyDown = (e: React.KeyboardEvent) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            handleSubmit(e);
        }
    };

    return (
        <div className="flex flex-col h-full bg-transparent">
            {/* Header */}
            <div className="flex items-center justify-between px-6 py-4 bg-gradient-to-r from-ethica-dark to-ethica-primary text-white">
                <div className="flex items-center gap-3">
                    <div className="p-2 bg-white/10 rounded-full">
                        <Leaf className="w-5 h-5" />
                    </div>
                    <div>
                        <h2 className="font-semibold">Ethica</h2>
                        <p className="text-xs text-white/70">Intelligence Écoféministe Consciente</p>
                    </div>
                </div>

                <div className="flex items-center gap-4">
                    {/* Model Selector with Eco Stats */}
                    <div className="hidden sm:flex items-center gap-3">
                        {selectedModel && availableModels[selectedModel]?.eco && (
                            <div className="flex items-center gap-2 text-xs text-white/80 bg-white/10 px-2 py-1 rounded-md" title="Impact Écologique Estimé">
                                <span>{availableModels[selectedModel].eco.water}</span>
                                <span className="text-white/30">|</span>
                                <span>{availableModels[selectedModel].eco.co2}</span>
                            </div>
                        )}

                        <select
                            value={selectedModel}
                            onChange={(e) => setSelectedModel(e.target.value)}
                            className="bg-white/10 border border-white/20 rounded-lg px-2 py-1 text-xs text-white focus:outline-none focus:ring-1 focus:ring-white/50 cursor-pointer max-w-[200px]"
                        >
                            {/* Free / OpenRouter Tier */}
                            <optgroup label="✨ Gratuits & Expérimental">
                                {Object.entries(availableModels)
                                    .filter(([id]) => id.includes('free') || id.includes('flash-exp'))
                                    .map(([id, info]) => (
                                        <option key={id} value={id} className="text-ethica-dark bg-white">
                                            ✨ {id.split(':')[0].split('/').pop()}
                                        </option>
                                    ))}
                            </optgroup>

                            {/* Mistral (French) */}
                            <optgroup label="🇫🇷 Mistral (Souverain)">
                                {Object.entries(availableModels)
                                    .filter(([id, info]) => info.provider === 'mistral' || id.includes('mistral'))
                                    .map(([id, info]) => (
                                        <option key={id} value={id} className="text-ethica-dark bg-white">
                                            🇫🇷 {id.split('/').pop()}
                                        </option>
                                    ))}
                            </optgroup>

                            {/* Others */}
                            <optgroup label="🌍 Autres Modèles">
                                {Object.entries(availableModels)
                                    .filter(([id, info]) =>
                                        !id.includes('free') &&
                                        !id.includes('flash-exp') &&
                                        info.provider !== 'mistral' &&
                                        !id.includes('mistral')
                                    )
                                    .map(([id, info]) => (
                                        <option key={id} value={id} className="text-ethica-dark bg-white">
                                            {id.split('/').pop()}
                                        </option>
                                    ))}
                            </optgroup>
                        </select>
                    </div>

                    <div className="flex items-center gap-2">
                        <span className="w-2 h-2 rounded-full bg-green-400 animate-pulse"></span>
                        <span className="text-xs text-white/70">En ligne</span>
                    </div>
                </div>
            </div>

            {/* Seed Modes */}
            <div className="flex gap-2 px-4 py-3 bg-ethica-light/50 overflow-x-auto">
                {SEED_MODES.map(mode => (
                    <button
                        key={mode.id}
                        onClick={() => setActiveSeedMode(activeSeedMode === mode.id ? null : mode.id)}
                        className={`flex items-center gap-2 px-3 py-1.5 rounded-full text-xs font-medium transition-all whitespace-nowrap ${activeSeedMode === mode.id
                            ? 'bg-ethica-primary text-white'
                            : 'bg-white/80 text-ethica-dark hover:bg-ethica-accent'
                            }`}
                    >
                        <span>{mode.emoji}</span>
                        {mode.name}
                    </button>
                ))}
            </div>

            {/* Messages */}
            <div className="flex-1 overflow-y-auto px-4 py-4 space-y-4">
                {messages.map(message => (
                    <div
                        key={message.id}
                        className={`flex ${message.role === 'user' ? 'justify-end' : 'justify-start'} animate-slide-in`}
                    >
                        <div
                            className={`max-w-[80%] rounded-2xl px-4 py-3 ${message.role === 'user'
                                ? 'bg-ethica-primary text-white rounded-br-md'
                                : 'bg-ethica-light text-ethica-dark rounded-bl-md'
                                }`}
                        >
                            <p className="text-sm whitespace-pre-wrap">{message.content}</p>
                            {message.role === 'assistant' && message.model && (
                                <div className="flex items-center gap-2 mt-2 pt-2 border-t border-ethica-secondary/20">
                                    <Sparkles className="w-3 h-3 text-ethica-secondary" />
                                    <span className="text-xs text-gray-500">
                                        {message.model} • {message.tokens} tokens
                                    </span>
                                </div>
                            )}
                        </div>
                    </div>
                ))}

                {isLoading && (
                    <div className="flex justify-start">
                        <div className="bg-ethica-light rounded-2xl rounded-bl-md px-4 py-3">
                            <div className="flex items-center gap-2">
                                <Loader2 className="w-4 h-4 text-ethica-primary animate-spin" />
                                <span className="text-sm text-gray-500">Ethica réfléchit...</span>
                            </div>
                        </div>
                    </div>
                )}

                <div ref={messagesEndRef} />
            </div>

            {/* Input */}
            <form onSubmit={handleSubmit} className="p-4 bg-white/80 border-t border-ethica-accent">
                <div className="flex items-end gap-3">
                    <div className="flex-1 relative">
                        <textarea
                            ref={inputRef}
                            value={input}
                            onChange={e => setInput(e.target.value)}
                            onKeyDown={handleKeyDown}
                            placeholder="Écris ton message à Ethica..."
                            className="w-full px-4 py-3 bg-ethica-light/50 rounded-xl border border-ethica-secondary/20 focus:outline-none focus:ring-2 focus:ring-ethica-primary/30 resize-none text-sm"
                            rows={1}
                            disabled={isLoading}
                        />
                    </div>
                    <button
                        type="submit"
                        disabled={!input.trim() || isLoading}
                        className="p-3 bg-ethica-primary text-white rounded-xl hover:bg-ethica-dark transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
                    >
                        <Send className="w-5 h-5" />
                    </button>
                </div>
                <p className="text-xs text-gray-400 mt-2 text-center">
                    🌱 Chaque message est tracé pour minimiser l'impact écologique
                </p>
            </form>
        </div>
    );
}
