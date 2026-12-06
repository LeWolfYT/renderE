import pyray as rl
#rendertexture manager 9000
render_textures = {}

def acquire_rt(width, height):
    key = (width, height)
    if key not in render_textures:
        render_textures[key] = set()
    if len(render_textures[key]) == 0:
        render_textures[key].add(rl.load_render_texture(*key))
    return render_textures[key].pop()

def release_rt(rt : rl.RenderTexture):
    if rt is not None:
        render_textures[(rt.texture.width, rt.texture.height)].add(rt)