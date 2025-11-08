// Script to fetch images from Unsplash based on place names
// This script helps download images for the Alexandria tourism website

const places = {
    historical: [
        { name: 'قلعة قايتباي الإسكندرية', id: 'qaitebay', filename: 'qaitebay.jpg' },
        { name: 'عمود السواري الإسكندرية', id: 'pompey', filename: 'pompey-pillar.jpg' },
        { name: 'المسرح الروماني الإسكندرية', id: 'theater', filename: 'roman-theater.jpg' },
        { name: 'قصر المنتزه الإسكندرية', id: 'montazah', filename: 'montazah-palace.jpg' },
        { name: 'متحف المجوهرات الملكية الإسكندرية', id: 'jewelry', filename: 'jewelry-museum.jpg' },
        { name: 'مقابر كوم الشقافة الإسكندرية', id: 'catacombs', filename: 'kom-el-shokafa.jpg' },
        { name: 'منطقة بحري الإسكندرية', id: 'bahari', filename: 'bahari-alexandria.jpg' }
    ],
    religious: [
        { name: 'مسجد المرسي أبو العباس الإسكندرية', id: 'aboelabbas', filename: 'abo-elabbas-mosque.jpg' },
        { name: 'كنيسة القديس مرقص الإسكندرية', id: 'stmark', filename: 'st-mark-church.jpg' }
    ],
    cultural: [
        { name: 'مكتبة الإسكندرية', id: 'library', filename: 'alexandria-library.jpg' },
        { name: 'متحف الفنون الجميلة الإسكندرية', id: 'artmuseum', filename: 'fine-arts-museum.jpg' },
        { name: 'مركز الإبداع الفني الإسكندرية', id: 'artcenter', filename: 'art-center.jpg' },
        { name: 'شارع النبي دانيال الإسكندرية', id: 'danielstreet', filename: 'nabi-danial-street.jpg' }
    ],
    food: [
        { name: 'مطعم محمد أحمد الإسكندرية', id: 'mohamedahmed', filename: 'mohamed-ahmed-restaurant.jpg' },
        { name: 'أسماك شعبان الإسكندرية', id: 'shaban', filename: 'shaban-fish.jpg' },
        { name: 'فطير القلاع الإسكندرية', id: 'fatir', filename: 'feteer-elaalat.jpg' }
    ],
    entertainment: [
        { name: 'حدائق أنطونيادس الإسكندرية', id: 'antoniades', filename: 'antoniades-gardens.jpg' },
        { name: 'حدائق المنتزه الإسكندرية', id: 'montazah-gardens', filename: 'montazah-gardens.jpg' },
        { name: 'شارع فؤاد الإسكندرية', id: 'fouad-street', filename: 'fouad-street.jpg' },
        { name: 'قهوة علي هندي الإسكندرية', id: 'alihindi', filename: 'ali-hindi-cafe.jpg' }
    ]
};

// Function to get image URL from Unsplash (free, no API key needed for basic use)
function getUnsplashImageUrl(query, width = 1920, height = 1080) {
    // Using Unsplash Source API (free, no API key required)
    const encodedQuery = encodeURIComponent(query);
    return `https://source.unsplash.com/${width}x${height}/?${encodedQuery}`;
}

// Alternative: Use placeholder service with better quality
function getPlaceholderImageUrl(query, width = 1920, height = 1080) {
    const encodedQuery = encodeURIComponent(query);
    return `https://api.unsplash.com/photos/random?query=${encodedQuery}&w=${width}&h=${height}&fit=crop`;
}

// For browser use - creates image elements with Unsplash URLs
function createImageElements() {
    const allPlaces = [
        ...places.historical,
        ...places.religious,
        ...places.cultural,
        ...places.food,
        ...places.entertainment
    ];

    allPlaces.forEach(place => {
        const imgUrl = getUnsplashImageUrl(place.name + ' Egypt Alexandria');
        console.log(`${place.filename}: ${imgUrl}`);
    });
}

// Export for use in HTML
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { places, getUnsplashImageUrl };
}

