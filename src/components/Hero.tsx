export default function Hero() {
    return (
        <section className="relative pt-32 pb-20 px-6 overflow-hidden">
            <div className="absolute inset-0 z-0">
                <div className="absolute top-0 left-0 w-full h-full bg-gradient-to-b from-ethica-primary/10 to-transparent"></div>
                <div className="absolute -top-24 -right-24 w-96 h-96 bg-ethica-secondary/20 rounded-full blur-3xl"></div>
                <div className="absolute top-1/2 -left-24 w-72 h-72 bg-blue-400/10 rounded-full blur-3xl"></div>
            </div>

            <div className="container mx-auto relative z-10 text-center max-w-4xl">
                <div className="inline-flex items-center px-3 py-1 rounded-full bg-ethica-primary/10 text-ethica-primary text-sm font-medium mb-6 border border-ethica-primary/20">
                    <span className="w-2 h-2 rounded-full bg-ethica-primary mr-2"></span>
                    Sustainable Automation for a Greener Future
                </div>

                <h1 className="text-5xl md:text-7xl font-bold text-ethica-dark mb-6 leading-tight tracking-tight">
                    Connect your tools. <br />
                    <span className="text-transparent bg-clip-text bg-gradient-to-r from-ethica-primary to-ethica-secondary">Reduce your footprint.</span>
                </h1>

                <p className="text-xl text-gray-600 mb-10 max-w-2xl mx-auto leading-relaxed">
                    Ethica Clawdbot isn't just about efficiency—it's about responsibility.
                    Track the environmental impact of your automations and choose integrations that align with your values.
                </p>

                <div className="flex flex-col sm:flex-row items-center justify-center gap-4">
                    <button className="px-8 py-4 bg-ethica-primary text-white rounded-full font-semibold hover:bg-ethica-dark transition-all shadow-lg hover:shadow-xl hover:-translate-y-1">
                        Start offseting today
                    </button>
                    <button className="px-8 py-4 bg-white text-ethica-dark border border-gray-200 rounded-full font-semibold hover:border-ethica-primary hover:text-ethica-primary transition-all">
                        View methodology
                    </button>
                </div>
            </div>
        </section>
    );
}
