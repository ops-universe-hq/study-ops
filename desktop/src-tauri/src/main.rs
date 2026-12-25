// Stops Windows opening a console window next to the app. No effect on macOS.
#![cfg_attr(not(debug_assertions), windows_subsystem = "windows")]

fn main() {
    study_ops_desktop::run()
}
