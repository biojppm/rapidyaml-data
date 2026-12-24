## parse benchmark: url32

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-url32-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-url32-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: url32

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-url32-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-url32-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-url32: MB/s](./ryml-bm-parse-url32-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-url32-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-url32: CPU time](./ryml-bm-parse-url32-cmp-cpu_time_ms.png)](./ryml-bm-parse-url32-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                     parse benchmark: url32                                     |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  261.81 |  30.26x | 2925.71% |          1.68 |       0.03x |     -96.69% |
| ryml.ievt_noresize  |  272.19 |  31.46x | 3045.62% |          1.61 |       0.03x |     -96.82% |
| ryml.tree           |  262.00 |  30.28x | 2927.84% |          1.68 |       0.03x |     -96.70% |
| libyaml_arena       |   75.42 |   8.72x |  771.63% |          5.82 |       0.11x |     -88.53% |
| libyaml_arena_reuse |   77.31 |   8.93x |  793.41% |          5.68 |       0.11x |     -88.81% |
| libfyaml_arena      |    0.23 |   0.03x |  -97.36% |       1924.03 |      37.92x |    3691.87% |
| yamlcpp_arena       |    8.65 |   1.00x |    0.00% |         50.74 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

