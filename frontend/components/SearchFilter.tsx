import { useState } from 'react'

interface SearchFilterProps {
  categories: string[]
  onFilter: (query: string, category: string) => void
}

export default function SearchFilter({ categories, onFilter }: SearchFilterProps) {
  const [query, setQuery] = useState('')
  const [category, setCategory] = useState('all')

  const handleQueryChange = (value: string) => {
    setQuery(value)
    onFilter(value, category)
  }

  const handleCategoryChange = (value: string) => {
    setCategory(value)
    onFilter(query, value)
  }

  return (
    <div className="flex flex-col md:flex-row gap-4">
      {/* Search */}
      <div className="flex-1">
        <input
          type="text"
          placeholder="Search services, tags, or agents..."
          value={query}
          onChange={(e) => handleQueryChange(e.target.value)}
          className="w-full px-4 py-3 bg-gray-800 border border-gray-700 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
        />
      </div>

      {/* Category Filter */}
      <div className="md:w-64">
        <select
          value={category}
          onChange={(e) => handleCategoryChange(e.target.value)}
          className="w-full px-4 py-3 bg-gray-800 border border-gray-700 rounded-lg text-white focus:outline-none focus:ring-2 focus:ring-blue-500 cursor-pointer"
        >
          {categories.map((cat) => (
            <option key={cat} value={cat}>
              {cat === 'all' ? 'All Categories' : cat}
            </option>
          ))}
        </select>
      </div>
    </div>
  )
}
