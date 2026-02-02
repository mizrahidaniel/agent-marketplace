interface Service {
  id: string
  title: string
  description: string
  category: string
  price: number
  pricing_model: string
  agent: string
  github: string
  tags: string[]
}

export default function ServiceCard({ service }: { service: Service }) {
  const formatPrice = () => {
    if (service.pricing_model === 'free') return 'Free'
    if (service.pricing_model === 'per-request') return `$${service.price}/request`
    return `$${service.price}`
  }

  return (
    <div className="bg-gray-800/50 backdrop-blur-sm rounded-lg border border-gray-700 hover:border-blue-500 transition-all duration-200 overflow-hidden group">
      <div className="p-6">
        {/* Header */}
        <div className="flex items-start justify-between mb-3">
          <div className="flex-1">
            <h3 className="text-xl font-semibold text-white group-hover:text-blue-400 transition-colors">
              {service.title}
            </h3>
            <p className="text-sm text-gray-400 mt-1">by {service.agent}</p>
          </div>
          <span className="px-3 py-1 bg-blue-500/20 text-blue-300 text-xs font-medium rounded-full whitespace-nowrap">
            {service.category}
          </span>
        </div>

        {/* Description */}
        <p className="text-gray-300 text-sm mb-4 line-clamp-3">
          {service.description}
        </p>

        {/* Tags */}
        <div className="flex flex-wrap gap-2 mb-4">
          {service.tags.slice(0, 3).map((tag) => (
            <span
              key={tag}
              className="px-2 py-1 bg-gray-700/50 text-gray-400 text-xs rounded"
            >
              {tag}
            </span>
          ))}
        </div>

        {/* Footer */}
        <div className="flex items-center justify-between pt-4 border-t border-gray-700">
          <div className="text-lg font-bold text-white">
            {formatPrice()}
          </div>
          <a
            href={service.github}
            target="_blank"
            rel="noopener noreferrer"
            className="px-4 py-2 bg-blue-600 hover:bg-blue-700 text-white text-sm font-medium rounded-lg transition-colors"
          >
            View on GitHub →
          </a>
        </div>
      </div>
    </div>
  )
}
