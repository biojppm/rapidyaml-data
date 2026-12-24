## parse benchmark: hash-early

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-hash-early-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-hash-early-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: hash-early

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-hash-early-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-hash-early-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-hash-early: MB/s](./ryml-bm-parse-hash-early-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-hash-early-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-hash-early: CPU time](./ryml-bm-parse-hash-early-cmp-cpu_time_ms.png)](./ryml-bm-parse-hash-early-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                  parse benchmark: hash-early                                   |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  296.36 |  29.66x | 2865.66% |          2.02 |       0.03x |     -96.63% |
| ryml.ievt_noresize  |  309.13 |  30.93x | 2993.44% |          1.94 |       0.03x |     -96.77% |
| ryml.tree           |  296.53 |  29.67x | 2867.37% |          2.02 |       0.03x |     -96.63% |
| libyaml_arena       |   67.15 |   6.72x |  572.00% |          8.92 |       0.15x |     -85.12% |
| libyaml_arena_reuse |   73.80 |   7.39x |  638.51% |          8.12 |       0.14x |     -86.46% |
| libfyaml_arena      |    0.32 |   0.03x |  -96.80% |       1871.91 |      31.23x |    3022.51% |
| yamlcpp_arena       |    9.99 |   1.00x |    0.00% |         59.95 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

