## emit benchmark: dquo-dense

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-dquo-dense-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-dquo-dense-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: dquo-dense

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-dquo-dense-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-dquo-dense-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dquo-dense: MB/s](./ryml-bm-emit-dquo-dense-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-dquo-dense-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dquo-dense: CPU time](./ryml-bm-emit-dquo-dense-cmp-cpu_time_ms.png)](./ryml-bm-emit-dquo-dense-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                                  emit benchmark: dquo-dense                                  |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  492.50 |   7.80x |  679.55% |          1.46 |       0.13x |     -87.17% |
| ryml.tree         |  511.16 |   8.09x |  709.09% |          1.41 |       0.12x |     -87.64% |
| fyaml_str_reserve |   41.77 |   0.66x |  -33.88% |         17.21 |       1.51x |      51.25% |
| fyaml_str         |   42.49 |   0.67x |  -32.74% |         16.92 |       1.49x |      48.68% |
| fyaml_ostream     |   41.96 |   0.66x |  -33.58% |         17.13 |       1.51x |      50.55% |
| yamlcpp_          |   63.18 |   1.00x |    0.00% |         11.38 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

