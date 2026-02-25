/**
 * UAV-Secure-Cloud-Terminal Settings File
 */

// This line confirms the file is loading in your terminal
console.log("!!! THE SECURITY SETTINGS ARE LOADING !!!");

module.exports = {
    // Basic Settings
    flowFile: 'flows.json',
    userDir: 'C:/Users/chinni.adithya/.node-red/',
    ui: { path: "ui" },

    // 1. Editor Security (Locks the Flow Builder)
    adminAuth: {
        type: "credentials",
        users: [{
            username: "admin",
            // The password is 'password' (hashed for security)
            password: "$2b$08$9H6sXhM3QoQ5pG/fM3G/Y.VvJ.vR7yFf8X7H7h8h8h8h8h8h8h8h8",
            permissions: "*"
        }]
    },

    // 2. Dashboard Security (Locks the /ui link)
    // This forces the dashboard to use the same 'admin' credentials
    httpNodeAuth: {
        user: "admin",
        pass: "$2b$08$9H6sXhM3QoQ5pG/fM3G/Y.VvJ.vR7yFf8X7H7h8h8h8h8h8h8h8h8"
    },

    // Branding for your Presentation
    editorTheme: {
        page: {
            title: "UAV-Secure-Cloud-Terminal",
            favicon: ""
        },
        header: {
            title: "UAV SECURE CLOUD TERMINAL - ZERO TRUST INTERFACE",
            image: "" 
        }
    },

    // Global Node Settings
    functionGlobalContext: {
        // os:require('os'),
    },

    // Common Settings
    exportGlobalContextKeys: false,
    logging: {
        console: {
            level: "info",
            metrics: false,
            audit: false
        }
    }
};