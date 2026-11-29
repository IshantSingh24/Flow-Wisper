plugins { id("org.jetbrains.kotlin.jvm"); application }
kotlin { jvmToolchain(21) }
dependencies { implementation(project(":core")) }
application { mainClass = "flowwisper.cli.MainKt"; applicationName = "flowwisper-cli" }
