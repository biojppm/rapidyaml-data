## parse benchmark: cjk-dquo

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-cjk-dquo-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-cjk-dquo-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: cjk-dquo

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-cjk-dquo-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-cjk-dquo-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-cjk-dquo: MB/s](./ryml-bm-parse-cjk-dquo-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-cjk-dquo-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-cjk-dquo: CPU time](./ryml-bm-parse-cjk-dquo-cmp-cpu_time_ms.png)](./ryml-bm-parse-cjk-dquo-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                   parse benchmark: cjk-dquo                                    |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  690.02 |  38.10x | 3709.88% |          0.47 |       0.03x |     -97.38% |
| ryml.ievt_noresize  |  642.30 |  35.46x | 3446.45% |          0.51 |       0.03x |     -97.18% |
| ryml.tree           |  601.50 |  33.21x | 3221.13% |          0.54 |       0.03x |     -96.99% |
| libyaml_arena       |  133.82 |   7.39x |  638.90% |          2.45 |       0.14x |     -86.47% |
| libyaml_arena_reuse |  133.18 |   7.35x |  635.35% |          2.46 |       0.14x |     -86.40% |
| libfyaml_arena      |    2.03 |   0.11x |  -88.79% |        161.18 |       8.92x |     791.96% |
| yamlcpp_arena       |   18.11 |   1.00x |    0.00% |         18.07 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

