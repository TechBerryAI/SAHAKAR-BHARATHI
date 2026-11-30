package com.example.sahakarbharati

import android.app.Application
import com.example.sahakarbharati.data.AppContainer
import com.example.sahakarbharati.features.yatra.YatraTrackingService

class SahakarApp : Application() {
    lateinit var container: AppContainer
        private set

    override fun onCreate() {
        super.onCreate()
        container = AppContainer(this)
        container.session.onCleared = { YatraTrackingService.stop(this) }
    }
}
