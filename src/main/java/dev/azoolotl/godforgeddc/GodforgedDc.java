package dev.azoolotl.godforgeddc;

import net.fabricmc.api.ModInitializer;
import net.minecraft.util.Identifier;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

/**
 * Common/server-safe entrypoint for GODFORGEDDC.
 */
public final class GodforgedDc implements ModInitializer {
    public static final String MOD_ID = "godforgeddc";
    public static final Logger LOGGER = LoggerFactory.getLogger(MOD_ID);

    @Override
    public void onInitialize() {
        LOGGER.info("GODFORGEDDC initialized.");
    }

    /**
     * Creates an identifier in this mod's namespace.
     */
    public static Identifier id(String path) {
        return Identifier.of(MOD_ID, path);
    }
}
