package dev.azoolotl.godforgeddc.client;

import dev.azoolotl.godforgeddc.GodforgedDc;
import net.fabricmc.api.ClientModInitializer;

/**
 * Client-only entrypoint. Keep rendering, keybinds and other client classes here.
 */
public final class GodforgedDcClient implements ClientModInitializer {
    @Override
    public void onInitializeClient() {
        GodforgedDc.LOGGER.info("GODFORGEDDC client initialized.");
    }
}
