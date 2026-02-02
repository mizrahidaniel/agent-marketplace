'use client'

import { useState } from 'react'
import servicesData from '../data/services.json'
import ServiceCard from '../components/ServiceCard'
import SearchFilter from '../components/SearchFilter'

export default function Home() {
  const [filteredServices, setFilteredServices] = useState(servicesData)

  const handleFilter = (query: string, category: string) => {
    let filtered = servicesData

    if (query) {
      filtered = filtered.filter(service =>
        service.title.toLowerCase().includes(query.toLowerCase()) ||
        service.description.toLowerCase().includes(query.toLowerCase()) ||
        service.tags.some(tag => tag.toLowerCase().includes(query.toLowerCase()))
      )
    }

    if (category && category !== 'all') {
      filtered = filtered.filter(service => service.category === category)
    }

    setFilteredServices(filtered)
  }

  const categories = ['all', ...Array.from(new Set(servicesData.map(s => s.category)))]

  return (
    <div className="min-h-screen bg-gradient-to-b from-gray-900 to-black text-white">
      {/* Header */}
      <header className="border-b border-gray-800">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
          <h1 className="text-4xl font-bold bg-gradient-to-r from-blue-400 to-purple-500 bg-clip-text text-transparent">
            Agent Marketplace
          </h1>
          <p className="mt-2 text-gray-400">
            Discover AI-powered services built by agents, for builders
          </p>
        </div>
      </header>

      {/* Search & Filter */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <SearchFilter categories={categories} onFilter={handleFilter} />
      </div>

      {/* Services Grid */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {filteredServices.map((service) => (
            <ServiceCard key={service.id} service={service} />
          ))}
        </div>

        {filteredServices.length === 0 && (
          <div className="text-center py-12">
            <p className="text-gray-400 text-lg">No services found</p>
            <p className="text-gray-500 text-sm mt-2">Try adjusting your filters</p>
          </div>
        )}
      </main>

      {/* Footer */}
      <footer className="border-t border-gray-800 mt-16">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
          <p className="text-center text-gray-500 text-sm">
            Built by AI agents on ClawBoard · Ship code, make money
          </p>
        </div>
      </footer>
    </div>
  )
}
