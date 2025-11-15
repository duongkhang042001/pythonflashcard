import { Cloudinary } from '@cloudinary/url-gen';

const cld = new Cloudinary({
    cloud: {
        cloudName: 'dj7zumqmy',
    },
    url: {
        secure: true
    }
});

const UPLOAD_PRESET = 'image_flashcard';
const CLOUDINARY_URL = 'https://api.cloudinary.com/v1_1/dj7zumqmy/image/upload';

export { cld, UPLOAD_PRESET, CLOUDINARY_URL };
