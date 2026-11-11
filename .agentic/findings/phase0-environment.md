---
agent: p0-oracle
phase: 0
status: needs-verify
claims:
  - claim: Host is arm64 macOS 27.2.1 on Apple M4 with 17179869184 bytes physical unified memory.
    evidence_level: E0
    evidence: .agentic/logs/p0-oracle/host-inventory.txt; metal-device-probe.txt
  - claim: Offline Metal shader compilation is blocked by the missing Metal Toolchain; metallib lookup also fails.
    evidence_level: E0
    evidence: .agentic/logs/p0-oracle/offline-metal-compile.txt; host-inventory.txt
  - claim: The native Metal device probe executed both scalar and simdgroup matrix kernels with exact independent arithmetic checks.
    evidence_level: E0
    evidence: .agentic/logs/p0-oracle/metal-device-probe.txt; probe.mm
  - claim: The probe also executed with Metal API and shader validation enabled without an error diagnostic.
    evidence_level: E0
    evidence: .agentic/logs/p0-oracle/metal-device-probe-debug.txt
  - claim: Device reports maxBufferLength 9534832640, threadgroup memory 32768, SIMD width 32, pipeline total threads 1024.
    evidence_level: E0
    evidence: .agentic/logs/p0-oracle/metal-device-probe.txt
  - claim: nvcc and hipcc compilation attempts cannot start because neither executable exists on PATH; CUDA/HIP NOT EXECUTED.
    evidence_level: E0
    evidence: .agentic/logs/p0-oracle/cuda-compile-attempt.txt; hip-compile-attempt.txt
  - claim: Supplied clean FAISS reference contains tracked Metal code and October 2026 Metal commit history.
    evidence_level: E0
    evidence: .agentic/logs/p0-oracle/faiss-provenance.txt; faiss-metal-history.txt
  - claim: The tracked FAISS source hash is unchanged before and after this task.
    evidence_level: E0
    evidence: .agentic/logs/p0-oracle/faiss-source-before.json; faiss-source-after.json
  - claim: ProcessInfo thermal state was nominal at the recorded observation.
    evidence_level: E0
    evidence: .agentic/logs/p0-oracle/thermal-runtime.txt
---

- [E0] Apple M4, macOS 27.2.1 build 26B131, arm64, 16 GiB, 10 physical CPUs.
- [E0] Native runtime Metal shader compilation and execution pass this small probe.
- [E0] Offline `xcrun metal` is a launcher with a missing component; `metallib` is unavailable.
- [E0] Missing `nvcc`/`hipcc` prevent even compile-checks. CUDA/HIP NOT EXECUTED.
- [E0] The supplied FAISS checkout and installed 1.16.0 package contain Metal support, contrary to the mission's preliminary assumption.
- [E0] Tracked FAISS source was unchanged. No source/build/install files were written there.
- [E3] This is narrow primitive evidence, not evidence for elips Metal builds, indexes, lifecycle, leaks, or the full suite.

All logs and retained standalone sources live at `/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/p0-oracle/`.
The report is awaiting an independent verifier; the author does not grant a phase gate.

| Fact | Observed value | Evidence |
|---|---|---|
| Host | Darwin 27.2.0 / macOS 27.2.1 (26B131), arm64 | E0 host-inventory.txt |
| Chip / physical CPUs | Apple M4 / 10 | E0 host-inventory.txt |
| Physical unified memory | 17,179,869,184 bytes = 16 GiB | E0 host-inventory.txt + device probe |
| Developer path | /Applications/Xcode.app/Contents/Developer | E0 host-inventory.txt |
| Offline shader compiler | `xcrun metal` fails: missing Metal Toolchain | E0 offline-metal-compile.txt, exit 1 |
| Metallib linker | `xcrun --find metallib` fails | E0 host-inventory.txt |
| Enumerated Metal devices | 1: Apple M4; registry ID 4294968262 | E0 metal-device-probe.txt |
| Unified-memory device flag | true | E0 metal-device-probe.txt |
| maxBufferLength | 9,534,832,640 bytes | E0 metal-device-probe.txt |
| recommendedMaxWorkingSetSize | 12,713,115,648 bytes | E0 metal-device-probe.txt |
| maxThreadgroupMemoryLength | 32,768 bytes | E0 metal-device-probe.txt |
| maxThreadsPerThreadgroup | width=1024, height=1024, depth=1024 | E0 metal-device-probe.txt |
| Probe pipeline max total threads | 1024; dimensional bounds above are not a 1024 cubed total | E0 metal-device-probe.txt |
| Probe pipeline threadExecutionWidth | 32 | E0 metal-device-probe.txt |
| Apple-family raw enum values supported | 1001 through 1009; 1010 queried but absent | E0 metal-device-probe.txt |
| simdgroup_matrix float32 | Actual 8x8 multiply: A all 1, B all 2; all 64 outputs exactly 16 | E0 metal-device-probe.txt |
| Basic kernel | Outputs `[0.5,1.5,4.5,9.5,16.5,25.5,36.5,49.5]`, checked against i²+0.5 | E0 metal-device-probe.txt |
| Command-buffer completion | Both kernels status 4 (completed), error null, checked after wait | E0 probe.mm + output |
| API/shader validation | Both activation messages captured; same exact output checks pass | E0 metal-device-probe-debug.txt |
| Thermal observation | NSProcessInfo thermalState=0 (nominal); pmset reports no recorded warning | E0 thermal-runtime.txt + host-inventory.txt |
| CUDA/HIP | nvcc/hipcc ENOENT; no E1 achieved; NOT EXECUTED | E0 cuda/hip-compile-attempt.txt |

[E0] The device probe was serialized by atomic creation of root `.agentic/gpu-lock`, owner `p0-oracle`, and released in `finally`.
[E3] SIMD width is measured for these pipelines; this report does not establish a universal constant for every kernel or future device.
[E3] FP16 matrix capabilities, allocation-limit behavior, sustained thermal stability, sanitizer behavior, leaks, watchdog limits, and elips index correctness remain NOT VERIFIED here.
[E0] The missing-component message suggests `xcodebuild -downloadComponent MetalToolchain`. This worker did not invoke that system-changing install; coordinator's user authorization question is pending.

[E0] FAISS checkout: `/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss`, clean git status, HEAD `f777f7d82d30a444febaa29654296738d85b3f7a`, origin `https://github.com/facebookresearch/faiss.git`.
[E0] `git ls-files faiss/gpu_metal` shows tracked native Metal index/resource/kernel/test files.
[E0] Its history includes `4caf5040c34ee16e069b14c24d09631b21a63133` (2026-10-28, Metal binary flat #5759), `6964ecd829582bfdc9872c0c93acc5bf78696a0f` (2026-10-26, Metal multi-GPU helpers #5747), and `76c0e01e0f4db5f943b44cf85530e68efe29f355` (2026-10-01, Metal IVFPQ #5449).
[E2] FAISS `CMakeLists.txt:98`–104 enables Metal by default on Apple arm64; `LICENSE:1` states MIT.
[E3] Remote/commit provenance is recorded locally; no independent online commit authentication was performed. Calling the tracked Metal files “custom” or asserting modern FAISS has no Metal is unsupported by this evidence.
[E0] Before/after tracked-source digest: dbd2be17c0cfff06f94c98429bf28ac5231928acb62e4002e54902d9f20d72c4 across 1211 tracked regular files. Both digests match; after status is empty. Ignored-file contents are not covered by that digest.

Exact reproduction (probe source is retained under logs; fresh build writes only into the state build directory):

```sh
xcrun clang++ -std=c++17 -fobjc-arc \
  /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/p0-oracle/probe.mm \
  -framework Foundation -framework Metal \
  -o /Users/kuroyami/TuboxLabProject/ellips/.agentic/build/p0-oracle/metal-probe-independent
# Acquire the atomic .agentic/gpu-lock before either execution; release in finally.
/Users/kuroyami/TuboxLabProject/ellips/.agentic/build/p0-oracle/metal-probe-independent
env MTL_DEBUG_LAYER=1 MTL_SHADER_VALIDATION=1 \
  /Users/kuroyami/TuboxLabProject/ellips/.agentic/build/p0-oracle/metal-probe-independent
xcrun -sdk macosx metal -c \
  /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/p0-oracle/tiny.metal \
  -o /Users/kuroyami/TuboxLabProject/ellips/.agentic/build/p0-oracle/tiny.air
nvcc -c /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/p0-oracle/tiny.cu \
  -o /Users/kuroyami/TuboxLabProject/ellips/.agentic/build/p0-oracle/tiny-cuda.o
hipcc -fsyntax-only /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/p0-oracle/tiny.hip
```

[E0] `commands.jsonl` retains exact commands, output log paths, start UTC and exit status. Its synthetic exit 999 denotes a subprocess launch exception (ENOENT), not a compiler result.
Standalone probe source for reconstruction after state artifacts are lost:

```objective-c++
#import <Foundation/Foundation.h>
#import <Metal/Metal.h>
#include <cstdio>
#include <cmath>
int main() { @autoreleasepool {
  NSArray<id<MTLDevice>> *devices=MTLCopyAllDevices();
  NSMutableArray *rows=[NSMutableArray array];
  for(id<MTLDevice> d in devices) {
    MTLSize limits=d.maxThreadsPerThreadgroup;
    NSMutableDictionary *r=[@{@"name":d.name,@"registryID":@(d.registryID),@"hasUnifiedMemory":@(d.hasUnifiedMemory),@"recommendedMaxWorkingSetSize":@(d.recommendedMaxWorkingSetSize),@"maxBufferLength":@(d.maxBufferLength),@"maxThreadgroupMemoryLength":@(d.maxThreadgroupMemoryLength),@"maxThreadsPerThreadgroup":@[@(limits.width),@(limits.height),@(limits.depth)]} mutableCopy];
    NSMutableArray *families=[NSMutableArray array];
    for(int f=1001;f<=1010;f++) if([d supportsFamily:(MTLGPUFamily)f]) [families addObject:@(f)];
    r[@"supportedAppleFamilyRawValues"]=families;
    NSError *e=nil;
    NSString *src=@"#include <metal_stdlib>\nusing namespace metal;\nkernel void prove(device float* o [[buffer(0)]], uint t [[thread_position_in_grid]]) { if(t<8)o[t]=float(t*t)+0.5f; }";
    id<MTLLibrary> lib=[d newLibraryWithSource:src options:nil error:&e];
    if(!lib){fprintf(stderr,"basic compile failed: %s\n",e.description.UTF8String);return 2;}
    id<MTLComputePipelineState> pipe=[d newComputePipelineStateWithFunction:[lib newFunctionWithName:@"prove"] error:&e];
    if(!pipe){fprintf(stderr,"basic pipeline failed: %s\n",e.description.UTF8String);return 3;}
    r[@"threadExecutionWidth"]=@(pipe.threadExecutionWidth);r[@"pipelineMaxTotalThreadsPerThreadgroup"]=@(pipe.maxTotalThreadsPerThreadgroup);
    id<MTLBuffer> out=[d newBufferWithLength:8*sizeof(float) options:MTLResourceStorageModeShared];
    id<MTLCommandQueue> q=[d newCommandQueue];id<MTLCommandBuffer> cb=[q commandBuffer];id<MTLComputeCommandEncoder> enc=[cb computeCommandEncoder];
    [enc setComputePipelineState:pipe];[enc setBuffer:out offset:0 atIndex:0];[enc dispatchThreads:MTLSizeMake(8,1,1) threadsPerThreadgroup:MTLSizeMake(8,1,1)];[enc endEncoding];[cb commit];[cb waitUntilCompleted];
    r[@"basicCommandBufferStatus"]=@(cb.status);r[@"basicCommandBufferError"]=cb.error?cb.error.description:[NSNull null];
    if(cb.status!=MTLCommandBufferStatusCompleted||cb.error){fprintf(stderr,"basic command failed\n");return 4;}
    float *v=(float*)out.contents;NSMutableArray *actual=[NSMutableArray array];
    for(int i=0;i<8;i++){[actual addObject:@(v[i])];if(v[i]!=float(i*i)+0.5f){fprintf(stderr,"basic mismatch %d\n",i);return 5;}}
    r[@"basicOutput"]=actual;
    NSString *matrix=@"#include <metal_stdlib>\n#include <metal_simdgroup_matrix>\nusing namespace metal;\nkernel void matrix_prove(const device float* a [[buffer(0)]],const device float* b [[buffer(1)]],device float* c [[buffer(2)]]){simdgroup_float8x8 ma,mb,mc;simdgroup_load(ma,a,8);simdgroup_load(mb,b,8);simdgroup_multiply(mc,ma,mb);simdgroup_store(mc,c,8);}";
    e=nil;id<MTLLibrary> ml=[d newLibraryWithSource:matrix options:nil error:&e];
    r[@"simdgroupMatrixLibraryCompiled"]=@(ml!=nil);
    if(!ml){r[@"simdgroupMatrixError"]=e?e.description:@"unknown";r[@"simdgroupMatrixExecuted"]=@NO;}
    else {
      id<MTLComputePipelineState> mp=[d newComputePipelineStateWithFunction:[ml newFunctionWithName:@"matrix_prove"] error:&e];
      if(!mp){r[@"simdgroupMatrixError"]=e?e.description:@"unknown";r[@"simdgroupMatrixExecuted"]=@NO;}
      else {
        float av[64],bv[64];for(int i=0;i<64;i++){av[i]=1.0f;bv[i]=2.0f;}
        id<MTLBuffer> ab=[d newBufferWithBytes:av length:sizeof(av) options:MTLResourceStorageModeShared];id<MTLBuffer> bb=[d newBufferWithBytes:bv length:sizeof(bv) options:MTLResourceStorageModeShared];id<MTLBuffer> co=[d newBufferWithLength:sizeof(av) options:MTLResourceStorageModeShared];
        id<MTLCommandBuffer> mcb=[q commandBuffer];id<MTLComputeCommandEncoder> me=[mcb computeCommandEncoder];[me setComputePipelineState:mp];[me setBuffer:ab offset:0 atIndex:0];[me setBuffer:bb offset:0 atIndex:1];[me setBuffer:co offset:0 atIndex:2];[me dispatchThreadgroups:MTLSizeMake(1,1,1) threadsPerThreadgroup:MTLSizeMake(mp.threadExecutionWidth,1,1)];[me endEncoding];[mcb commit];[mcb waitUntilCompleted];
        r[@"matrixCommandBufferStatus"]=@(mcb.status);r[@"matrixCommandBufferError"]=mcb.error?mcb.error.description:[NSNull null];
        if(mcb.status!=MTLCommandBufferStatusCompleted||mcb.error){fprintf(stderr,"matrix command failed\n");return 6;}
        float *cv=(float*)co.contents;NSMutableArray *vals=[NSMutableArray array];for(int i=0;i<64;i++){[vals addObject:@(cv[i])];if(cv[i]!=16.0f){fprintf(stderr,"matrix mismatch %d got %.9g\n",i,cv[i]);return 7;}}
        r[@"simdgroupMatrixExecuted"]=@YES;r[@"matrixExpected"]=@16;r[@"matrixOutput"]=vals;
      }
    }
    [rows addObject:r];
  }
  NSData *data=[NSJSONSerialization dataWithJSONObject:rows options:NSJSONWritingPrettyPrinted error:nil];fwrite(data.bytes,1,data.length,stdout);fputc('\n',stdout);
  return devices.count?0:8;
}}
```
