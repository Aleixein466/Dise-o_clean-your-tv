package com.gathin.tvhome;

import android.content.Context;
import android.graphics.Canvas;
import android.graphics.Paint;
import android.graphics.RectF;
import android.os.SystemClock;
import android.util.AttributeSet;
import android.view.View;

import java.util.Random;

/**
 * falling_petals (config.xml, off by default): a few cherry petals drifting down over the wallpaper. About 24 ovals
 * redrawn at most 20 times a second, only while Home is started (MainActivity calls start/stop); nothing is
 * allocated per frame. Local switch for one TV, not part of the upstream launcher.
 */
public class PetalsView extends View implements Runnable {
    private static final int COUNT = 24;
    private static final long FRAME_MS = 50;
    private static final int[] COLORS = {0xFFFFC1D3, 0xFFFFB0C8, 0xFFF7A1BC, 0xFFFFD6E2, 0xFFFF9EBB};

    private final Paint paint = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final RectF oval = new RectF();
    private final Random random = new Random();
    // x, y in px; fall speed and sway in px per second; phase and spin in radians / degrees
    private final float[] x = new float[COUNT], y = new float[COUNT], speed = new float[COUNT], sway = new float[COUNT],
            phase = new float[COUNT], size = new float[COUNT], spin = new float[COUNT], angle = new float[COUNT];
    private final int[] color = new int[COUNT];
    private boolean running, seeded;
    private long last;

    public PetalsView(Context context, AttributeSet attrs) {
        super(context, attrs);
        setWillNotDraw(false);
    }

    @Override
    public boolean hasOverlappingRendering() {
        return false;
    }

    void start() {
        if (running) return;
        running = true;
        setVisibility(VISIBLE);
        last = SystemClock.uptimeMillis();
        removeCallbacks(this);
        postOnAnimation(this);
    }

    void stop() {
        running = false;
        removeCallbacks(this);
    }

    @Override
    public void run() {
        if (!running) return;
        invalidate();
        postDelayed(this, FRAME_MS);
    }

    private void reset(int i, boolean anywhere) {
        float d = getResources().getDisplayMetrics().density;
        x[i] = random.nextFloat() * getWidth();
        y[i] = anywhere ? random.nextFloat() * getHeight() : -20 * d;
        size[i] = (4 + random.nextFloat() * 5) * d;
        speed[i] = (18 + random.nextFloat() * 30) * d;
        sway[i] = (8 + random.nextFloat() * 22) * d;
        phase[i] = random.nextFloat() * 6.28f;
        spin[i] = 20 + random.nextFloat() * 70;
        angle[i] = random.nextFloat() * 360;
        color[i] = COLORS[random.nextInt(COLORS.length)];
    }

    @Override
    protected void onDraw(Canvas canvas) {
        if (getWidth() == 0) return;
        if (!seeded) {
            for (int i = 0; i < COUNT; i++) reset(i, true);
            seeded = true;
        }
        long now = SystemClock.uptimeMillis();
        float dt = Math.min(0.1f, (now - last) / 1000f);
        last = now;
        float t = now / 1000f;
        for (int i = 0; i < COUNT; i++) {
            y[i] += speed[i] * dt;
            angle[i] += spin[i] * dt;
            float px = x[i] + sway[i] * (float) Math.sin(t * 0.9f + phase[i]);
            if (y[i] > getHeight() + size[i] * 2) reset(i, false);
            paint.setColor(color[i]);
            paint.setAlpha(200);
            canvas.save();
            canvas.rotate(angle[i], px, y[i]);
            oval.set(px - size[i], y[i] - size[i] * 0.55f, px + size[i], y[i] + size[i] * 0.55f);
            canvas.drawOval(oval, paint);
            canvas.restore();
        }
    }
}
