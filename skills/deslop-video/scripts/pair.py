"""Make a full-frame, original-first comparison using one audio source."""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import subprocess


def inspect(path):
    data = json.loads(subprocess.check_output([
        'ffprobe', '-v', 'error', '-count_frames', '-show_streams',
        '-of', 'json', str(path)]))
    streams = data['streams']
    video = next(s for s in streams if s['codec_type'] == 'video')
    rate = Fraction(video['avg_frame_rate'])
    if rate <= 0 or rate != Fraction(video['r_frame_rate']):
        raise ValueError('Provide a constant frame rate source')
    return (video['width'], video['height'], rate, int(video['nb_read_frames']),
            video.get('sample_aspect_ratio', '1:1')), streams


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('original', 'revision', 'output'):
        parser.add_argument(key, type=Path)
    args = parser.parse_args()
    a, b, out = (p.resolve() for p in (args.original, args.revision, args.output))
    if out.exists() or out.suffix.lower() != '.mov':
        parser.error('Choose an unused .mov output path')
    spec, streams = inspect(a)
    if spec != inspect(b)[0]:
        parser.error('Size, frame rate, frame count and pixel aspect must match')
    _, _, rate, frames, _ = spec
    audio = next((s for s in streams if s['codec_type'] == 'audio'), None)
    if not audio:
        parser.error('Original requires audio')
    sr = int(audio['sample_rate'])
    samples = round(frames * sr / rate)
    if abs(float(audio['duration']) * sr - samples) > sr / rate:
        parser.error('Source audio duration differs by more than one frame')
    graph = (
        '[0:v:0]setpts=PTS-STARTPTS[v0];[1:v:0]setpts=PTS-STARTPTS[v1];'
        '[v0][v1]concat=n=2:v=1:a=0[v];'
        f'[0:a:0]apad=whole_len={samples},atrim=end_sample={samples},'
        'asetpts=PTS-STARTPTS,asplit=2[a0][a1];'
        '[a0][a1]concat=n=2:v=0:a=1[a]')
    subprocess.run(['ffmpeg', '-v', 'error', '-n', '-i', str(a), '-i', str(b),
                    '-filter_complex', graph, '-map', '[v]', '-map', '[a]',
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '15',
                    '-r', str(rate), '-c:a', 'pcm_s16le', str(out)], check=True)
    result, _ = inspect(out)
    if result[:3] != spec[:3] or result[3] != 2 * frames:
        raise ValueError('Unexpected output timing')
    print(f'{out.name}   {frames} + {frames} frames   {rate} fps   {samples} samples per arm')


if __name__ == '__main__':
    main()
