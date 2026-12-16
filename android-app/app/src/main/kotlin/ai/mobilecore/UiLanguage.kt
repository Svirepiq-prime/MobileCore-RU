package ai.mobilecore

import android.content.Context

internal object UiLanguage {
    val codes = listOf("ru", "en", "zh")
    val names = arrayOf("Русский", "English", "简体中文")
    private const val KEY = "language"
    private const val PREFS = "interface"
    @Volatile private var strings: Map<String, String> = emptyMap()
    var code = "ru"
        private set

    val space get() = if (code == "zh") "" else " "

    fun load(context: Context) {
        val saved = context.getSharedPreferences(PREFS, Context.MODE_PRIVATE).getString(KEY, null)
        code = codes.firstOrNull { it == saved } ?: "ru"
        strings = if (code == "zh") emptyMap() else {
            context.assets.open("interface/$code.tsv").bufferedReader().useLines { lines ->
                lines.associate { it.substringBefore('\t') to it.substringAfter('\t') }
            }
        }
    }

    fun select(context: Context, index: Int) {
        context.getSharedPreferences(PREFS, Context.MODE_PRIVATE)
            .edit().putString(KEY, codes[index]).apply()
        load(context)
    }

    fun translate(source: String) = strings[source] ?: source
}

internal fun uiText(source: String) = UiLanguage.translate(source)
